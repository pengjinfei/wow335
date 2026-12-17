"""For each multi-spawn stay pack, compare engage coverage to watchdog and pull traces."""
import csv
import gzip
import re
import sys
from collections import Counter
from pathlib import Path

groups = {579: {126945, 126946, 126958}, 627: {126953, 126963, 126964}, 655: {126954, 126955},
          700: {126947, 126948, 126959}, 1237: {126902, 126920, 126934}}
items = {25: 579, 26: 627, 27: 655, 29: 700, 59: 1237}


def scan(path):
    starts, counts = {}, {k: Counter() for k in groups}
    with gzip.open(path / 'events.tsv.gz', 'rt') as f:
        for line in f:
            if '\tcreature_engage:' in line:
                guid = int(re.search(r'spawn_id=(\d+)', line)[1])
                starts.setdefault(guid, int(line.split('\t', 1)[0]))
    with gzip.open(path / 'Playerbots.txt.gz', 'rt', errors='replace') as f:
        for line in f:
            if 'dungeon-run bot=' not in line or 'item=' not in line:
                continue
            m = re.search(r'item=(\d+)', line)
            if not m or int(m[1]) not in items:
                continue
            along = items[int(m[1])]
            if 'pull item=' in line or 'skip item=' in line:
                assert 'along=' + str(along) + ' ' in line, line
            for key, text in [('pull', 'pull item='), ('wait', 'waiting at the pull spot of item='),
                              ('restart', 'restarting progress timer'), ('skip', 'skip item=')]:
                counts[along][key] += int(text in line)
    for along, members in groups.items():
        c = counts[along]
        times = [starts[g] for g in members if g in starts]
        yield [along, *(c[key] for key in ('pull','wait','restart','skip')),
               ' '.join(map(str, sorted(members - starts.keys()))),
               max(times)-min(times) if len(times) == len(members) else '']


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('batch realm along pull wait restart skip absent spread_ms'.split())
    for batch in map(Path, sys.argv[1:]):
        for path in sorted(batch.glob('realm*')):
            for row in scan(path):
                out.writerow([batch.name, path.name, *row])
