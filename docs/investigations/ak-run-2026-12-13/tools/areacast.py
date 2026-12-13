"""Non-tank hits by Shadow Crash (60849/60835) and Jedoga's Cyclone Strike (60030/56855), and deaths with one of them
the killing blow. Usage: areacast.py <realmdir>..."""
import gzip, sys, collections
SPELLS = {'60849': 'crash', '60835': 'crash', '60030': 'cyclone', '56855': 'cyclone'}
MEMBERS = ('1092', '1093', '1094', '1095')
hits = collections.Counter(); runs = 0; deaths = collections.Counter()
for d in sys.argv[1:]:
    runs += 1; last = {}
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8: continue
        if p[1] == 'damage' and p[3] in MEMBERS:
            last[p[3]] = SPELLS.get(p[4])
            if p[4] in SPELLS: hits[SPELLS[p[4]]] += 1
        elif p[1] == 'death' and p[2] in MEMBERS and last.get(p[2]):
            deaths[last[p[2]]] += 1
print(f'runs={runs} non-tank hits {dict(hits)} per run ' +
      ' '.join(f'{k}={v / runs:.2f}' for k, v in hits.items()) + f' killing blows {dict(deaths)}')
