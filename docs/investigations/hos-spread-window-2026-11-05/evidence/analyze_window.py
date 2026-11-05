"""Rebuild spacing at actual Ground Slam casts using timestamped roster positions."""
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('spread', ROOT.parents[1] / 'hos-shatter-spread-2026-11-05/evidence/analyze.py')
spread = importlib.util.module_from_spec(spec)
spec.loader.exec_module(spread)
spread.ROOT = ROOT
phases = ['p1'] if '--p1' in sys.argv else ['p2'] if '--p2' in sys.argv else ['p1', 'n1', 'p2', 'n2', 'n3']
reports = []
for phase in phases:
    registry = ROOT / f'{phase}-runs.json'
    if '--closed' in sys.argv and not registry.exists():
        continue
    runs = json.loads(registry.read_text())
    assert len(runs) == (1 if phase in ('p1', 'p2') else 5)
    if '--closed' in sys.argv:
        runs = [r for r in runs if r['closed']]
    else:
        assert all(r['closed'] for r in runs)
    for run in runs:
        realm = run['realm']
        if phase == 'n2':
            rows = [line.split('\t', 7) for line in (ROOT / f'n2-realm{realm}-events.tsv').read_text().splitlines()]
            assert not any(r[4] == '50833' and r[1] == 'spell' for r in rows)
            reports.append(dict(phase=phase, realm=realm, run=run['run'], attempt=run['attempt'],
                                terminal=(ROOT / f'n2-realm{realm}-terminal.tsv').read_text().strip(),
                                classification='excluded_environment_interruption', full_hos_denominator=False,
                                planned_full_hos_denominator=True, krystallus_coverage=False,
                                player_death_events=sum(r[1] == 'death' and r[5] == '0' for r in rows)))
            print(phase, realm, run['run'], 'excluded: clamshell sleep, no Krystallus coverage')
            continue
        report = spread.analyze(phase, realm)
        roles = report['roles']
        healer = next(g for g, role in roles.items() if role == 'priest_disc')
        rows = [line.split('\t', 7) for line in (ROOT / f'{phase}-realm{realm}-events.tsv').read_text().splitlines()]
        assert all(len(r) == 8 for r in rows)
        slams = [int(r[0]) for r in rows if r[1] == 'spell' and r[4] == '50827' and r[5] == '27977']
        slam_source = 'observed boss spell 50827'
        if not slams:
            # Full-run collection subscribes to Sjonnir, so untargeted Krystallus casts are filtered out.
            applications = []
            for row in rows:
                if row[1] == 'spell' and row[4] == '50833' and int(row[2]) in roles:
                    ms = int(row[0])
                    if not applications or ms - applications[-1] > 25:
                        applications.append(ms)
            slams = [ms - 2000 for ms in applications]
            slam_source = 'estimated from first roster spell 50833 minus DBC 2000ms; positions sampled about 1Hz'
        snapshots = []
        positions = {}
        alive = {}
        next_slam = 0
        for row in rows:
            ms, source = int(row[0]), int(row[2])
            while next_slam < len(slams) and ms >= slams[next_slam]:
                t = slams[next_slam]
                snapshot = {roles[g]: dict(ms=p[0], map=p[1], pos=p[2], age_ms=t - p[0], alive=alive.get(g)) for g, p in positions.items()}
                h = snapshot.get('priest_disc')
                if h and h['alive'] and h['map'] == 599 and h['age_ms'] <= 2000:
                    peers = [p for role, p in snapshot.items() if role != 'priest_disc' and p['alive'] and p['map'] == 599 and p['age_ms'] <= 2000]
                    nearest = min((math.dist(h['pos'][:2], p['pos'][:2]) for p in peers), default=None)
                else:
                    nearest = None
                snapshots.append(dict(ms=t, roles=snapshot, healer_nearest_center2d=nearest))
                next_slam += 1
            if row[1] == 'state' and source in roles and row[7].startswith('pos:'):
                positions[source] = (ms, int(row[6]), list(map(float, row[7][4:].split(','))))
            if row[1] == 'state' and source in roles and row[7].startswith('resource:'):
                alive[source] = 'alive=true' in row[7]
            if row[1] == 'death' and source in roles:
                alive[source] = False
        report.update(run=run['run'], attempt=run['attempt'], full_hos_denominator=phase in ('n1', 'n3'),
                      ground_slam_time_source=slam_source,
                      ground_slam_snapshots=snapshots,
                      healer_stoned_ms=[int(r[0]) for r in rows if r[1] == 'spell' and r[4] == '50812' and int(r[2]) == healer],
                      elemental_shatter=[r for r in rows if r[1] == 'damage' and r[4] == '61547' and r[5] == '15438'])
        extra = (ROOT / f'{phase}-realm{realm}-spread.txt').read_text().splitlines()
        report['preparation_records'] = sum('slammed=false' in l for l in extra)
        report['preparation_moves'] = sum('slammed=false' in l and 'moved=true' in l for l in extra)
        bursts = []
        for hit in (h for h in report['hits'] if h['target'] == 'priest_disc'):
            if not bursts or hit['ms'] - bursts[-1]['end_ms'] > 250:
                bursts.append(dict(start_ms=hit['ms'], end_ms=hit['ms'], total_damage=0, hits=[]))
            bursts[-1]['end_ms'] = hit['ms']
            bursts[-1]['total_damage'] += hit['damage']
            bursts[-1]['hits'].append(hit)
        report['healer_shatter_bursts_250ms'] = bursts
        held = ROOT / f'{phase}-realm{realm}-tank-hold.txt'
        report['tank_hold_records'] = held.read_text().splitlines() if held.exists() else []
        holds = report['tank_hold_records']
        tank_names = {line.split('bot=')[1].split()[0] for line in holds if 'role_tank=true' in line}
        report['tank_without_victim_holds'] = sum('role_tank=true' in line and 'victim_is_self=false' in line for line in holds)
        report['tank_spread_moves'] = sum('moved=true' in line and any('bot=' + name + ' ' in line for name in tank_names) for line in extra)
        admitted = []
        for line in extra:
            match = re.search(r'nearest=([\d.]+).*?best=([-\d.]+).*?score_before=([-\d.]+)', line)
            if match and 'moved=true' in line and float(match[2]) + .02 < float(match[1]) and float(match[2]) > float(match[3]) + .02:
                admitted.append(line)
        report['new_score_admissions'] = admitted
        reports.append(report)
        print(phase, realm, run['run'], report['terminal'].split('\t')[3], 'deaths', len(report['deaths']),
              'preparation moves', report['preparation_moves'],
              'pre-slam healer spacing', [round(s['healer_nearest_center2d'], 2) if s['healer_nearest_center2d'] is not None else None for s in snapshots],
              'healer pulses', report['healer_pulse_totals'])
(ROOT / ('closed-analysis.json' if '--closed' in sys.argv else phases[0] + '-analysis.json' if len(phases) == 1 else 'analysis.json')).write_text(json.dumps(reports, indent=2) + '\n')
