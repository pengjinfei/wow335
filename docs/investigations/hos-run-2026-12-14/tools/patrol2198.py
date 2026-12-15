"""Pack 2198's patrols (spawns 126695/703/713, 126696/704/714, giant 126734): who each one engaged first.
usage: python3 tools/patrol2198.py <batch>/realm*"""
import gzip, sys, re
SP = {126695, 126703, 126713, 126696, 126704, 126714, 126734}
TANK = 'Wxiwgdanfive'
tot = nt = runs = 0
for d in sys.argv[1:]:
    seen = {}
    with gzip.open(d + '/events.tsv.gz', 'rt') as f:
        for line in f:
            c = line.rstrip('\n').split('\t')
            if len(c) < 8 or not c[7].startswith('creature_engage'):
                continue
            m = re.search(r'spawn_id=(\d+)', c[7])
            if not m or int(m.group(1)) not in SP or int(m.group(1)) in seen:
                continue
            v = re.search(r'victim=(\S+)', c[7]).group(1)
            seen[int(m.group(1))] = v
    runs += 1
    tot += len(seen)
    bad = {k: v for k, v in seen.items() if v != TANK}
    nt += len(bad)
    if bad:
        print(d, bad)
print(f'runs={runs} engaged={tot} first_on_non_tank={nt}')
