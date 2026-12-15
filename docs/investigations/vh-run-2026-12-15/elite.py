"""First contact by a visible elite squad within 2.5 yards of a portal."""
from collections import Counter
import gzip
from math import dist
from pathlib import Path
import re
import sys
from first import kind

PORTALS = [(1877.51,850.104,44.66),(1918.37,853.437,47.16),(1936.07,803.198,53.37),
           (1927.61,758.436,51.45),(1890.64,753.471,48.72),(1908.31,809.657,38.70)]

if __name__ == '__main__':
    stats = Counter()
    for file in Path(sys.argv[1]).glob('realm*/events.tsv.gz'):
        tank, pos, seen = None, {}, set()
        for line in gzip.open(file, 'rt'):
            t, event, src, dst, spell, entry, amount, info = line.rstrip('\n').split('\t', 7)
            if info.startswith('tank_state:'):
                tank = src
            elif info.startswith('pos:'):
                pos[src] = tuple(map(float, info[4:].split(',')))
            elif info.startswith('creature_engage:') and kind.get(int(entry)) == 'elite' and src not in seen:
                seen.add(src)
                enemy = tuple(map(float, re.search(r' pos=([^ ]+)', info)[1].split(',')))
                portal = min(PORTALS, key=lambda p: dist(p, enemy))
                if dist(portal, enemy)>2.5 or tank not in pos or dst not in pos:
                    stats['other'] += 1
                    continue
                td = dist(pos[tank], portal)
                vd = dist(pos[dst], portal)
                stats[('tank_near' if td <= 8 else 'tank_away', 'tank' if dst == tank else ('under14' if vd < 14 else '14plus'))] += 1
                if dst != tank:
                    print(file.parent.name, t, entry, PORTALS.index(portal), round(td,1), dst, round(vd,1))
    assert stats
    print(stats)
