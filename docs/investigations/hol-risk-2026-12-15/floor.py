"""Compare floor-guard decisions with actual positions near node 655, before reaching 780."""
import csv
import gzip
import math
import sys
from collections import Counter
from pathlib import Path

out = csv.writer(sys.stdout, lineterminator='\n')
out.writerow(['batch', 'realm', 'direct', 'kept', 'near', 'low', 'min_z', 'mode_z', 'max_z'])
for batch in map(Path, sys.argv[1:]):
    for run in sorted(batch.glob('realm*')):
        counts, heights = Counter(), Counter()
        with gzip.open(run / 'Playerbots.txt.gz', 'rt', errors='replace') as lines:
            for line in lines:
                if 'path ends below floor dest=(1350.6,-158.1)' in line:
                    counts[line.strip().split(' -> ')[-1]] += 1
        with gzip.open(run / 'events.tsv.gz', 'rt') as lines:
            active = False
            for line in lines:
                detail = line.rstrip('\n').split('\t', 7)[-1]
                if detail.startswith('route_progress:'):
                    along = float(detail.split('=')[1].split()[0])
                    if along >= 780:
                        break
                    active = along >= 579
                if active and detail.startswith('pos:'):
                    x, y, z = map(float, detail[4:].split(','))
                    if math.hypot(x - 1350.6, y + 158.1) <= 2:
                        heights[z] += 1
        low = sum(n for z, n in heights.items() if z < 49)
        assert not set(counts) - {'direct', 'path kept'}
        out.writerow([batch.name, run.name, counts['direct'], counts['path kept'], sum(heights.values()), low,
                      min(heights, default=''), heights.most_common(1)[0][0] if heights else '', max(heights, default='')])
