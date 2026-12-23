"""Recount like-for-like full regressions from raw event rows, keeping aborted and wiped runs."""
import collections
import csv
import gzip
import json
import math
from pathlib import Path
import sys


def compare(root, split):
    baseline = None
    for number in [30, 34, 36, 47, 52, 54, 56, 58, 65]:
        ident = {30: 'r', 34: 'w', 36: 'm'}.get(number, 'full'+str(number))
        counts = collections.Counter()
        cases = collections.Counter()

        seen = set()
        for machine in 'lhw':
            for part in '123':
                name = machine+ident+part
                batch = root/('lm1r' if name == 'lm1' else name)
                assert (batch/'closure.json').is_file(), batch
                inputs = json.loads((batch/'inputs.json').read_text())
                for r in json.loads((batch/'runs.json').read_text()):
                    case = (machine, part, r['realm'], inputs['plan'][str(r['realm'])])
                    cases[case] += 1
                    seen.add((machine, r['realm'], r['run']))
                    terminal = r['terminal_row'].split('\t')
                    result = terminal[3]
                    counts[result] += 1
                    deaths = []
                    low = set()
                    positions, wounded = {}, []
                    lane = batch/('realm'+str(r['realm']))
                    roles = {}
                    for f in (lane/'rosters').glob('*slot-*.tsv'):
                        data = dict(line.split('\t', 1) for line in f.read_text().splitlines() if '\t' in line)
                        assert data['effective_cheats'] == '0', f
                        roles[data['guid'].split()[-1].encode()] = data['spec'].split('_')[0]
                    assert len(roles) == 5
                    with gzip.open(lane/'events.tsv.gz') as f:
                        for line in f:
                            if b'\tdeath\t' in line:
                                deaths.append(line.split(b'\t')[2])
                            elif not deaths and b'\tpos:' in line:
                                t, _, src, *_, detail = line.split(b'\t', 7)
                                if src in roles and detail.startswith(b'pos:'):
                                    positions[int(t), roles[src]] = tuple(map(float, detail[4:].split(b',')))
                            elif not deaths and b'\tresource:hp=' in line and b'in_combat=true alive=true' in line:
                                hp, maximum = map(int, line.split(b'resource:hp=')[1].split()[0].split(b'/'))
                                if 0 < 100*hp < 30*maximum:
                                    t, _, src, *_ = line.split(b'\t', 3)
                                    low.add(roles[src])
                                    wounded.append((int(t), roles[src]))
                    assert len(set(deaths)) == int(terminal[5]), lane
                    counts['low'] += bool(low)
                    counts['nonTankLow'] += bool(low-{'paladin'})
                    counts['lowNoDeath'] += bool(low and not deaths)
                    far = set()
                    for t, role in wounded:
                        if role == 'priest':
                            continue
                        a, b = positions.get((t, role)), positions.get((t, 'priest'))
                        if not a or not b:
                            counts['unpaired'] += 1
                        elif math.dist(a, b) > 40:
                            if role not in far:
                                print(number, batch.name, lane.name, case[3], role, t, round(math.dist(a, b), 1),
                                      bool(deaths), sep='\t', file=sys.stderr)
                            far.add(role)
                    counts['farTank'] += 'paladin' in far
                    counts['farDps'] += bool(far-{'paladin'})
                    counts['deadRuns'] += bool(deaths)
                    counts['victims'] += len(set(deaths))
                    counts['events'] += len(deaths)
                    counts['cleanKills'] += result == 'kill' and not deaths
                    if number > 58:  # by-dungeon.tsv compares the first four rounds with the next four
                        continue
                    totals = split[case[3], number >= 52]
                    totals.update(runs=1, kill=int(result == 'kill'), deadRuns=int(bool(deaths)),
                                  events=len(deaths), nonTankLow=int(bool(low-{'paladin'})))
        assert len(seen) == len(cases) == 66
        if baseline is None:
            baseline = cases
        assert cases == baseline, number
        yield [number]+[counts[k] for k in columns[1:]]


if __name__ == '__main__':
    columns = 'round kill wipe aborted cleanKills deadRuns victims events low nonTankLow lowNoDeath farTank farDps unpaired'.split()
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(columns)
    print('round', 'batch', 'lane', 'dungeon', 'role', 'ms', 'gap', 'deathInRun', sep='\t', file=sys.stderr)
    split = collections.defaultdict(collections.Counter)
    writer.writerows(compare(Path(sys.argv[1]), split))
    assert len(split)==32 and sum(v['events'] for v in split.values())==32
    if len(sys.argv)>2:
        with open(sys.argv[2], 'w') as f:
            out = csv.writer(f, delimiter='\t', lineterminator='\n')
            out.writerow(['dungeon', 'rounds', 'runs', 'kill', 'deadRuns', 'events', 'nonTankLow'])
            for (key, later), row in sorted(split.items()):
                assert row['runs']==split[key, not later]['runs']
                out.writerow([key, '52-58' if later else '30-47', *row.values()])
