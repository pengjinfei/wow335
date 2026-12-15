"""Count switches between portal keeper and DPS assist with no other successful action in between."""
from collections import Counter
import gzip
from pathlib import Path
import sys

def switches(log):
    last = {}
    counts = Counter()
    with gzip.open(log, 'rt') as lines:
        for line in lines:
            if ' A:' not in line or not line.rstrip().endswith(' - OK'):
                continue
            name, action = line.rstrip()[:-5].split(' A:', 1)
            if action == 'attack portal keeper':
                counts['keeper'] += 1
                if last.get(name) == 'dps assist':
                    counts['assist_keeper'] += 1
            elif action == 'dps assist' and last.get(name) == 'attack portal keeper':
                counts['keeper_assist'] += 1
            last[name] = action
    return counts

if __name__ == '__main__':
    total = Counter()
    for path in sorted(Path(sys.argv[1]).glob('realm*/Playerbots.txt.gz')):
        counts = switches(path)
        print(path.parent.name, counts)
        total.update(counts)
    assert total['keeper']
    print(total)

