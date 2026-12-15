"""Count idle, visible guardians/keepers by one-second unit samples before first contact."""
import collections
import gzip
from pathlib import Path
import sys

from first import kind

total = collections.Counter()
for f in sorted(Path(sys.argv[1]).glob('realm*/events.tsv.gz')):
    idle = collections.Counter()
    engaged = set()
    for line in gzip.open(f, 'rt'):
        t, event, src, dst, spell, entry, amount, info = line.rstrip('\n').split('\t',7)
        if kind.get(int(entry)) != "keeper":
            continue
        if info.startswith('creature_engage:') or (info.startswith('unit:') and 'combat=true' in info):
            engaged.add(src)
        if info.startswith('unit:') and 'alive=true combat=false' in info and src not in engaged:
            idle[src] += 1
    total.update(dict(seen=len(engaged | set(idle)), idle=sum(idle.values()),
                      late=sum(x>=20 for x in idle.values())))
    print(f.parent.name, [(s,x) for s,x in idle.items() if x>=20])
print(total)

