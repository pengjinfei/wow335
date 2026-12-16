"""TraceDue samples, not the number of ticks. Count premature fallback and skips by route distance."""
from collections import Counter
import gzip
from pathlib import Path
import sys

for root in map(Path,sys.argv[1:]):
    for lane in sorted(root.glob('realm*')) or [root]:
        pending, ahead, skips = Counter(), Counter(), Counter()
        for row in gzip.open(lane/'Playerbots.txt.gz','rt', errors='replace'):
            if 'dungeon-run bot=' not in row:
                continue
            if ' hold pending item=' in row:
                pending[row.split('item=')[1].strip()] += 1
            if 'every move refused, on at the floor node along=' in row:
                ahead[row.split('along=')[1].split()[0]] += 1
            if ' skip item=' in row:
                skips[row.split(' skip item=')[1].split()[0]] += 1
        print(lane.parent.name, lane.name, 'ahead', dict(ahead), 'skips', dict(skips), 'pending', dict(pending))
