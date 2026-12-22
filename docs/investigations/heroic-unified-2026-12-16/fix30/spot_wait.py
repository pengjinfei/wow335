"""Count explicit spot waits followed by a no-progress skip on the same item. Check the actual mob separately."""
from pathlib import Path
import gzip
import json
import sys
from collections import Counter


def scan(path):
    waits = Counter()
    skipped = set()
    with gzip.open(path, 'rt', errors='replace') as f:
        for line in f:
            if not line.startswith('dungeon-run '):
                continue
            if 'waiting at the pull spot of item=' in line:
                waits[line.split('item=')[1].split()[0]] += 1
            elif 'skip item=' in line and 'no progress for' in line:
                item = line.split('item=')[1].split()[0]
                if item in waits:
                    skipped.add(item)
    return waits, skipped


def run(d, batches):
    print('batch lane dungeon item waits skipped'.replace(' ', '\t'))
    for b in batches:
        for f in sorted((d/b).glob('realm*/terminal.json')):
            log = f.parent/'Playerbots.txt.gz'
            if not log.is_file():
                continue
            key = json.loads(f.read_text())['scenario'].split('-')[1]
            waits, skipped = scan(log)
            if b == 'hpit48' and f.parent.name == 'realm5':
                assert waits['56'] == 11 and '56' in skipped
            for item, n in waits.items():
                print(b, f.parent.name, key, item, n, int(item in skipped), sep='\t')


if __name__ == '__main__':
    root = Path(sys.argv[1])
    run(root, sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')))
