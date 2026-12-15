"""Check first contact while the tank is away, using the last sampled positions."""
import collections
import gzip
import math
from pathlib import Path
import re
import sys

from first import kind


def scan(run):
    tank = None
    seen, pos = set(), {}
    with gzip.open(run / 'events.tsv.gz', 'rt') as f:
        for line in f:
            t, event, src, dst, spell, entry, amount, info = line.rstrip('\n').split('\t', 7)
            if event != 'state':
                continue
            if info.startswith('tank_state:'):
                tank = src
            elif info.startswith('pos:'):
                pos[src] = tuple(map(float, info[4:].split(',')))
            elif info.startswith('creature_engage:') and int(entry) in kind and src not in seen:
                seen.add(src)
                if dst == tank or dst not in pos or tank not in pos:
                    continue
                enemy = tuple(map(float, re.search(r' pos=([^ ]+)', info)[1].split(',')))
                if math.dist(pos[tank], enemy) > 35:
                    yield kind[int(entry)], t, entry, dst, round(math.dist(pos[tank], enemy)), round(math.dist(pos[tank], pos[dst]))


if __name__ == '__main__':
    counts = collections.Counter()
    runs = sorted(Path(sys.argv[1]).glob('realm*/events.tsv.gz'))
    assert runs
    for events in runs:
        for row in scan(events.parent):
            print(events.parent.name, *row)
            counts[row[0]] += 1
    print(len(runs), 'runs, non-tank first contacts with tank >35 yd away', counts)

