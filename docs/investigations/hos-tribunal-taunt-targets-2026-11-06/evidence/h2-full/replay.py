from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
import gzip
import json
import re
import runpy
import sys
from types import SimpleNamespace

evidence = Path('docs/investigations/hos-tribunal-taunt-targets-2026-11-06/evidence')
scope = evidence/('h2' if '--checkpoint' in sys.argv else 'h2-full')
prior = evidence.parents[1]/'hos-shatter-reachable-2026-11-06/evidence'
audit_roster = runpy.run_path('scripts/audit_roster_snapshots.py')['audit']
read_events = runpy.run_path(str(evidence/'analyze_targets.py'))['read_rows']
baseline = {(r['realm'], r['spec']):r['fingerprint'] for r in json.loads((prior/'roster-audit.json').read_text())}

def analyze(run):
    phase, realm, run_id = (run[k] for k in ('phase','realm','run'))
    name = f'{phase}-realm{realm}'
    files = sorted((scope/'rosters'/phase/f'realm{realm}').glob('*.tsv'))
    assert len(files) == 5 and all(f.name.startswith(f'run-{run_id}-attempt-1-slot-') for f in files)
    reports, roles = [], {}
    for f in files:
        report = audit_roster(f)
        assert not report['errors'] and report['fingerprint'] == baseline[realm, report['spec']]
        guid = int(re.search(r'^guid\t.* Low: (\d+)$',f.read_text(),re.M)[1])
        assert guid not in roles and 'effective_cheats\t0' in f.read_text().splitlines()
        roles[guid] = report['spec']
        reports.append(dict(report,realm=realm,baseline_match=True))
    tank, = (guid for guid,role in roles.items() if role == 'paladin_prot')
    healer, = (guid for guid,role in roles.items() if role == 'priest_disc')
    event_path = scope/f'{name}-events.tsv'
    if not event_path.exists():
        compressed = event_path.with_suffix('.tsv.gz')
        events = read_events(SimpleNamespace(read_text=lambda: gzip.decompress(compressed.read_bytes()).decode()))
    else:
        events = read_events(event_path)
    offsets = [int(match[1])-event['ms'] for event in events if
               (match:=re.search(r'\bgaze_(?:spawn|tick):ms=(\d+)',event['detail']))]
    terminal = (scope/f'{name}-terminal.tsv').read_text().rstrip('\n').split('\t')
    assert int(terminal[0]) == run_id and int(terminal[2]) == run['attempt']
    result = dict(run, finished_at=terminal[1], result=terminal[3], duration_ms=int(terminal[4]),
                  reported_deaths=int(terminal[5]), notes=terminal[6])
    melee, tank_spells, tank_hits, incoming = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    shatter, bosses, deaths = Counter(), {}, []
    pulse_start = -10
    for e in events:
        kind, src, dst, entry, spell = (e[k] for k in ('kind','source','target','entry','spell'))
        if kind=='damage' and dst in roles:
            incoming[e['ms'],dst,src].append(e)
            if spell==61547:
                if e['ms']-pulse_start > 3:
                    pulse_start = e['ms']
                shatter[pulse_start,dst] += e['value']
        if kind=='death' and src in roles:
            last_hits=[x for ms in range(e['ms']-3,e['ms']+1)
                       for x in incoming[ms,src,dst] if x['index'] < e['index']]
            deaths.append(dict(role=roles[src], death=e, last_hit=last_hits[-1] if last_hits else None))
        if kind=='damage' and entry==27983 and spell==0:
            melee[src].append(e)
        if src==tank and kind=='spell' and spell in {31789,31790,62124}:
            tank_spells[spell,dst].append(e)
        if src==tank and kind=='damage':
            tank_hits[dst].append(e)
        if entry in {27977,27975,27978} and e['detail'].startswith('creature_engage:'):
            bosses.setdefault(entry,e['ms'])
        if e['detail'].startswith('tribunal_add_spawn:'):
            bosses.setdefault('tribunal',e['ms'])
    trace=scope/('TribunalTaunt.log' if phase=='p1' else f'{name}-TribunalTaunt.log')
    candidates, probes, by_guard = [], {}, defaultdict(list)
    movement=Counter()
    for line_no, line in enumerate(trace.read_text().splitlines(),1):
        m=re.search(r'(tribunal-(?:taunt-candidate|rd-prehit|heal-move)) (app_ms=.*)$', line)
        if not m:
            continue
        kind, raw=m.groups()
        if kind=='tribunal-heal-move':
            movement[re.search(r'\breason=(\S+)',raw)[1]] += 1
            continue
        data=dict(x.split('=',1) for x in raw.split())
        if int(data['tank']) != tank:
            continue
        key=tuple(data[k] for k in ('instance','guard','victim','app_ms'))
        if kind=='tribunal-rd-prehit':
            probes[key]=data
        else:
            row=dict(data, trace_line=line_no)
            candidates.append(row)
            by_guard[data['instance'],data['guard']].append(row)

    chosen=[c for c in candidates if c.get('early')=='true' and c['chosen']==c['victim']]
    offset=round(median(offsets)) if offsets else None
    if offset is not None:
        assert sum(abs(x-offset)<=3 for x in offsets)>=.9*len(offsets), Counter(offsets)
    if chosen:
        assert offset is not None, 'Early candidate without clock anchors'
    observations=[]
    for c in chosen:
        t=int(c['app_ms'])-offset
        guid=int(c['guard'])
        pre=probes[tuple(c[k] for k in ('instance','guard','victim','app_ms'))]
        parents=[e for e in tank_spells[31789,int(c['victim'])] if abs(e['ms']-t)<=3]
        effects=[e for e in tank_spells[31790,guid] if 'miss=0' in e['detail'] and abs(e['ms']-t)<=3]
        landed = effects[0] if parents and effects else None
        first = next(iter(melee[guid]),None)
        delay=first['ms']-landed['ms'] if first and landed and first['index']>landed['index'] else None
        outcome='no_landed_effect' if not landed else 'no_guard_melee' if not first else 'landed_after_first_melee' if delay is None else 'first_melee_tank' if first['target']==tank else 'first_melee_other'
        samples=[]
        if landed:
            for s in by_guard[c['instance'],c['guard']]:
                ms=int(s['app_ms'])-offset
                if landed['ms'] < ms <= landed['ms']+5500:
                    samples.append(dict(ms=ms,trace_line=s['trace_line'],victim=int(s['victim']),rd_aura=s['rd_aura']=='true'))
        before_swing = [s for s in samples if delay is not None and s['ms'] <= first['ms']]
        after_swing = [s for s in samples if delay is not None and s['ms'] >= first['ms']]
        aura_brackets_swing = bool(before_swing and after_swing and before_swing[-1]['rd_aura'] and after_swing[0]['rd_aura'])
        second_taunts = [x for key in ((31790,guid),(62124,guid)) for x in tank_spells[key]
                         if delay is not None and landed['index'] < x['index'] < first['index']]
        tank_damage_before_first=[x for x in tank_hits[guid] if delay is not None and landed['index'] < x['index'] < first['index']]
        observations.append(dict(sample=c,probe=pre, outcome=outcome, parent=parents, effects=effects,
            first_guard_melee=first, first_guard_melee_role=roles.get(first['target']) if first else None,
            candidate_rel_ms=t, candidate_to_first_melee_ms=first['ms']-t if first else None,
            delay_ms=delay, aura_brackets_first_melee=aura_brackets_swing, victim_and_aura_samples=samples,
            other_taunts_before_melee=second_taunts, tank_damage_before_first_melee=tank_damage_before_first))
    summary=dict(result,boss_engages_ms=bosses,roster_deaths=deaths, early_chosen=len(chosen),
        candidate_count=len(candidates), e1_outcomes=Counter(x['outcome'] for x in observations),
        aura_brackets_first_melee=sum(x['aura_brackets_first_melee'] for x in observations),
        healer_peak_shatter=max((d for (_,target),d in shatter.items() if target==healer),default=0),
        clock_offset_ms=offset, clock_anchors=len(offsets), move_rejections=movement)
    return summary,observations,reports

phase='p1' if '--checkpoint' in sys.argv else 'n1'
runs=json.loads((scope/f'{phase}-runs.json').read_text())
if '--checkpoint' not in sys.argv:
    assert [r['realm'] for r in runs]==list(range(1,6)) and all(r['closed'] for r in runs)
out=[]
rosters=[]
for r in runs:
    summary, observations, reports=analyze(r)
    out.append(dict(summary=summary,early_candidates=observations))
    rosters.extend(reports)
if '--checkpoint' in sys.argv:
    s=out[0]
    assert s['summary']['e1_outcomes'] == {'no_landed_effect':1,'first_melee_tank':1}
    x=next(x for x in s['early_candidates'] if x['outcome']=='first_melee_tank')
    assert x['delay_ms']==4539 and not x['aura_brackets_first_melee'] and s['summary']['move_rejections']=={'duplicate_destination':7}
else:
    (scope/'analysis.json').write_text(json.dumps(out,indent=2)+'\n')
    (scope/'roster-audit.json').write_text(json.dumps(rosters,indent=2)+'\n')
for obj in out:
    s=obj['summary']
    print(*(s[k] for k in ('realm','run','result','duration_ms','reported_deaths','boss_engages_ms','early_chosen','e1_outcomes','aura_brackets_first_melee')))
