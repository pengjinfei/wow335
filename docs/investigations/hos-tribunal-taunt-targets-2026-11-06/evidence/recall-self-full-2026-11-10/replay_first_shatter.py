"""Summarize first Krystallus Shatter and recall from a closed HoS cohort."""
from collections import Counter
import gzip
import json
from pathlib import Path
import runpy
import shlex
import sys
from types import SimpleNamespace

scope = Path(sys.argv[1])
evidence = scope.parent
read_rows = runpy.run_path(str(evidence / 'analyze_targets.py'))['read_rows']
ADD_ENTRIES = {27966, 27973, 27974}
FIRE_ELEMENTAL = 15438
BOSSES = {27977, 27975, 27978}

def first(rows, predicate):
    return next((row for row in rows if predicate(row)), None)

def trace_rows(path):
    for line_no, line in enumerate(path.read_text().splitlines(), 1):
        name, *fields = shlex.split(line)
        yield dict(line=line_no, name=name, **dict(word.split('=', 1) for word in fields))

def spell(row, spell_id):
    return row['kind'] == 'spell' and row['spell'] == spell_id and 'cast:' in row['detail']

def analyze(run, roster):
    prefix = f"n1-realm{run['realm']}"
    terminal = run['terminal_row'].split('\t')
    roles = {int(r['guid'].rsplit(' ', 1)[1]):r['spec'] for r in roster}
    tank, = (guid for guid, role in roles.items() if role == 'paladin_prot')
    healer, = (guid for guid, role in roles.items() if role == 'priest_disc')
    shaman, = (guid for guid, role in roles.items() if role == 'shaman_elemental')
    with gzip.open(scope/f'{prefix}-events.tsv.gz', 'rt') as stream:
        events = read_rows(SimpleNamespace(read_text=stream.read))
    deaths = [e for e in events if e['kind'] == 'death' and e['source'] in roles]
    encounters = {}
    for e in events:
        if e['entry'] in BOSSES and e['detail'].startswith('creature_engage:'):
            encounters.setdefault(str(e['entry']), e)
        if e['detail'].startswith('tribunal_add_spawn:'):
            encounters.setdefault('tribunal', e)
    trace = list(trace_rows(scope/f'{prefix}-KrystallusProbe.txt'))
    recalls = [r for r in trace if r['name'] == 'krystallus-recall']
    actions = [r for r in trace if r['name'] == 'krystallus-recall-action']
    shaman_casts = [e for e in events if e['source'] == shaman and
                    any(spell(e, x) for x in (2894, 36936, 39104, 57722))]
    boss = encounters.get('27977')
    anchor = first(trace, lambda r: r['name'] == 'krystallus-boss-engage'
                   and r['attempt'] == str(run['attempt']) and boss and r['boss'] == str(boss['source']))
    offset = int(anchor['app_ms']) - boss['ms'] if anchor else None
    if offset is not None:
        for r in trace:
            r['rel_ms'] = int(r['app_ms']) - offset
    totals = dict(
        recall_casts=sum(spell(e,36936) for e in shaman_casts),
        recall_actions=Counter(r['reason'] for r in actions),
        recall_triggers=Counter(r['reason'] for r in recalls),
        fire_summons=sum(spell(e,2894) for e in shaman_casts))
    clear_samples = []
    if offset is not None:
        for cast in (e for e in shaman_casts if spell(e,36936)):
            action = first(actions, lambda r: r['shaman'] == str(shaman) and
                           abs(r['rel_ms'] - cast['ms']) <= 3 and r['reason'] == 'passed'
                           and r['combat'] == 'false' and r['target_value'] == 'self target'
                           and r['target_guid'] == str(shaman))
            if not action:
                continue
            same_actor = [r for r in recalls if r['instance'] == action['instance'] and r['shaman'] == action['shaman']]
            before = next((r for r in reversed(same_actor) if r['line'] < action['line']), None)
            after = first(same_actor, lambda r:r['line'] > action['line'])
            if (before and before['active'] == 'true' and before['fire_alive'] == 'true' and before['fire_spell'] == '57722' and
                    abs(before['rel_ms']-action['rel_ms']) <= 2 and after and after['fire_guid'] == '0'
                    and not any(spell(e,57722) and cast['ms'] < e['ms'] <= after['rel_ms'] for e in shaman_casts)):
                clear_samples.append(dict(before=before, action=action, cast=cast, after=after))
    first_round = None
    if boss:
        fight = [r for r in events if boss['ms'] <= r['ms'] <= boss['ms']+35000]
        slow = first(fight, lambda r:r['source'] in roles and spell(r,50833))
        hit = first(fight, lambda r: spell(r, 61547) or
                    (r['kind']=='damage' and r['spell']==61547 and r['target'] in roles))
        end = hit['ms']+3 if hit else (slow['ms']+8000 if slow else boss['ms']+35000)
        window = [r for r in fight if r['ms'] <= end]
        active_adds = [r for r in window if r['entry'] in ADD_ENTRIES
                       and (r['detail'].startswith('creature_engage:') or r['kind']=='damage')]
        priest_add = [r for r in active_adds if r['target']==healer and r['kind']=='damage']
        priest_add_engage = [r for r in active_adds if r['target']==healer and r['detail'].startswith('creature_engage:')]
        add_guids = {r['source'] for r in active_adds}
        taunts = [r for r in fight if r['ms']<=end+1000 and r['source']==tank
                  and r['target'] in add_guids and (spell(r,31790) or spell(r,62124))]
        pulse = [r for r in window if hit and r['ms']>=hit['ms'] and r['kind']=='damage'
                 and r['spell']==61547 and r['target'] in roles]
        shatter_by_role = Counter()
        elemental_by_role = Counter()
        for r in pulse:
            shatter_by_role[roles[r['target']]] += r['value']
            if r['entry'] == FIRE_ELEMENTAL:
                elemental_by_role[roles[r['target']]] += r['value']
        sample_hp = next((r for r in reversed(events) if hit and r['ms']<hit['ms'] and r['source']==healer
                          and r['detail'].startswith('resource:')),None)
        positions_before = {}
        if hit:
            for r in reversed(window):
                if r['ms'] < hit['ms'] and r['source'] in roles and r['detail'].startswith('pos:'):
                    positions_before.setdefault(roles[r['source']], r)
        probe_adds = [r for r in trace if offset is not None and r['name']=='krystallus-add-engage'
                      and r['attempt']==str(run['attempt']) and boss['ms']-2 <= r['rel_ms'] <= end+2]
        element_slot = [r for r in recalls if offset is not None and r['fire_spell']=='2894' and r['fire_alive']=='true'
                        and boss['ms']-30000 <= r['rel_ms'] <= end]
        summon = next((r for r in reversed(shaman_casts) if r['ms'] <= boss['ms'] and spell(r,2894)), None)
        first_round = dict(slow=slow, shatter=hit, healer_hp_before=sample_hp, positions_before=positions_before,
                           active_add_events=active_adds, healer_add_engages=priest_add_engage, healer_add_hits=priest_add,
                           healer_add_damage_before_shatter=sum(r['value'] for r in priest_add if not hit or r['ms']<hit['ms']),
                           taunts=taunts, add_probes=probe_adds, last_2894_before_boss=summon,
                           elemental_slot_samples=element_slot, elemental_shatter=elemental_by_role,
                           shatter_damage=shatter_by_role, pulse=pulse)
    return dict(realm=run['realm'], run=run['run'], attempt=run['attempt'], result=terminal[3],
                duration_ms=int(terminal[4]), reported_deaths=int(terminal[5]), death_events=deaths,
                encounters=encounters, clock_offset_ms=offset, **totals,
                clear_samples=clear_samples, first_round=first_round)

roster = json.loads((scope/'roster-audit.json').read_text())
runs = json.loads((scope/'n1-runs.json').read_text())
assert [r['realm'] for r in runs] == list(range(1,6)) and all(r['closed'] for r in runs)
result = [analyze(r, [row for row in roster if row['realm']==r['realm']]) for r in runs]
print(json.dumps(result, ensure_ascii=False, indent=2))
