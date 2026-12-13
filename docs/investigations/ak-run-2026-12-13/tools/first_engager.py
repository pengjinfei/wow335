"""Who a pack's first engaged creature went for, per run. Usage: first_engager.py <spawn,spawn,...> <realmdir>..."""
import gzip, sys, collections, re
spawns = set(sys.argv[1].split(',')); c = collections.Counter()
for d in sys.argv[2:]:
    who = 'none'
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        if 'creature_engage' not in line: continue
        m = re.search(r'spawn_id=(\d+)', line)
        if m and m.group(1) in spawns:
            who = line.split('\t')[3]; break
    c[who] += 1
print(dict(c))
