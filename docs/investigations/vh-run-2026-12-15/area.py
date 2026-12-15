"""Count non-tank mage area hits in the first 4 s after a keeper add engages."""
from pathlib import Path
import gzip
import sys
from first import kind

runs = sorted(Path(sys.argv[1]).glob('realm*/events.tsv.gz'))
assert runs
for f in runs:
    first, hits = {}, set()
    for line in gzip.open(f, 'rt'):
        t, event, src, dst, spell, entry, amount, info = line.rstrip('\n').split('\t', 7)
        if info.startswith('creature_engage:') and kind.get(int(entry)) == 'adds':
            first.setdefault(src, int(t))
        if event == 'damage' and spell in ('42926', '42938') and dst in first and int(amount) > 0:
            if 0 <= int(t) - first[dst] <= 4000:
                hits.add(dst)
    print(f.parent.name, len(hits), len(first))

