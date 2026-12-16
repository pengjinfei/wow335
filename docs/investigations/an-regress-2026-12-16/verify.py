"""Check a consecutive pair against closure, frozen inputs and member events, not terminal counts alone."""
import gzip
import hashlib
import json
from math import dist
from pathlib import Path
from statistics import median
import sys

base = Path(__file__).resolve().parent
previous = None
attempts = set()
last_run = {}
fixtures = {}
assert len(sys.argv) == 3
for batch in sys.argv[1:]:
    root = base/batch
    def read(name):
        return json.loads((root/name).read_text())
    frozen, pre, end = map(read, ('inputs.json','preflight.json','closure.json'))
    assert end['configs_restored'] and end['pmon_restored'] and end['owned_processes_absent']
    assert not end['listeners'] and not any(end['other_unfinished'].values())
    assert end['dispatched_runs'] == 8 and end['frozen_inputs_unchanged'] == len(frozen['sha256']) == 18
    for name in ("controller", "plan"):
        path = root / ("controller.py" if name == "controller" else "plan.md")
        assert hashlib.sha256(path.read_bytes()).hexdigest() == frozen[name+"_sha256"]
    route, = (name for name in frozen["sha256"] if name.endswith(".route"))
    assert hashlib.sha256((root / Path(route).name).read_bytes()).hexdigest() == frozen["sha256"][route]
    keys = ['plan','sha256','binary','controller_sha256','plan_sha256','runtime_world_config_sha256','react']
    identity = [frozen[k] for k in keys] + [pre['binary_sha256']]
    for repo in ('core','playerbots','raidtest'):
        state = frozen['repositories'][repo]
        assert hashlib.sha256((root/f'{repo}-full.diff').read_bytes()).hexdigest()==state['diff_sha256']
        identity.append((state['head'],state['diff_sha256']))
    if previous:
        assert previous == identity, 'changed inputs'
    previous = identity
    durations, quiet = [], []
    casts = hits = 0
    for n in range(1,9):
        lane = root/f'realm{n}'
        archived = read(f"realm{n}/archived.json")
        assert archived["restored"] and archived["processes_exited"]
        rec = read(f'realm{n}/terminal.json')
        assert rec['closed'] and rec['realm']==n and rec['scenario']=='heroic-an-run-h5g'
        run, _, attempt, result, ms, dead, detail = rec['terminal_row'].split('\t')
        assert int(run)==rec['run'] and int(attempt)==rec['attempt'] and (n,attempt) not in attempts
        request = read(f'realm{n}/request.json')
        assert request['attempts'] == 1 and request['previous_max_run_id'] == int(run)-1
        assert n not in last_run or int(run) == last_run[n]+1
        last_run[n] = int(run)
        attempts.add((n,attempt))
        for slot in range(5):
            roster = lane/'rosters'/f'run-{run}-attempt-1-slot-{slot}.tsv'
            lines = roster.read_text().splitlines()
            assert {'effective_cheats\t0', 'valid\t1', 'level\t80', 'run\t'+run, 'attempt\t1'} <= set(lines)
            # Preparation buffs can change max_health. Compare equipped items and talents themselves.
            fixture = sorted(t for t in lines if t.startswith(('item\t','talent\t','spec\t','glyph\t')))
            assert all(any(t.startswith(k+'\t') for t in fixture) for k in ('item','talent','spec'))
            assert fixture == fixtures.setdefault(slot,fixture), roster
        assert result=='kill' and dead=='0' and detail=='boss state completion', (lane,rec['terminal_row'])
        durations.append(int(ms)/1000)
        with gzip.open(lane/'events.tsv.gz','rt') as stream:
            kinds, dead_bosses = set(), []
            crushers, adds = set(), {}
            members = set()
            engage = near = kill = tank = prev = boss = first = None
            for row in stream:
                ms,kind,src,dst,spell,entry,_,text = row.split('\t',7)
                ms = int(ms)
                kinds.add(kind)
                if text.startswith('tank_state:'):
                    tank = src
                if text.startswith('resource:'):
                    members.add(src)
                if dst == boss and src in members and kind in ('damage','spell') and not first:
                    assert near, (lane, 'contact before final approach sample', ms, src, spell)
                    first = ms
                if entry == '28922' and 'alive=false' in text:
                    crushers.add(src)
                if entry in ('29062','29063','29064','29096','29097','29098') and text.startswith('creature_engage:'):
                    adds.setdefault(src, ms)
                if entry in ('28684','28921') and 'alive=false' in text:
                    dead_bosses.append(entry)
                if entry == '28921':
                    assert not text.startswith('creature_evade:'), (lane,text)
                    if not near and text.startswith('unit:pos='):
                        boss = src
                        xyz = tuple(map(float, text[9:].split()[0].split(',')))
                        if dist(xyz, (530.42,560.003,733.225)) < 6:
                            assert len(crushers) == 3, lane
                            near = ms
                    if 'alive=false' in text:
                        kill = ms
                if entry == '29120' and text.startswith('creature_engage:'):
                    assert engage is None and dst == tank, (lane, 'unexpected pull', ms, dst)
                    engage = ms
                if entry == '29120' and text.startswith('unit:pos=') and 'casting=59433' in text:
                    casts += prev is None or ms-prev > 2500
                    prev = ms
                if entry == '29120' and spell == '59432' and kind in ('spell','damage'):
                    assert dst == tank, (lane,ms,dst)
                    hits += kind == 'spell'
            assert near and kill and adds and len(crushers) == 3 and max(adds.values()) <= near+20000, lane
            assert first and engage and prev and near <= first < kill < engage < prev, lane
            quiet.append((kill-max(adds.values()))/1000)
            assert dead_bosses == ['28684','28921'], (lane,dead_bosses)
            assert {'state','damage','spell'} <= kinds and not kinds & {'death','wipe'}, (lane,kinds)
    print(batch, pre['binary_sha256'], '8/8 zero deaths, min/median/max seconds',min(durations),round(median(durations),4),max(durations))
    print('24 crushers killed, no late adds, seconds from last new add to kill',*(round(t,3) for t in (min(quiet),median(quiet),max(quiet))),
          'Pound windows', casts, 'tank hits', hits, 'non-tank hits 0')
print('16 unique attempts, same frozen inputs')
