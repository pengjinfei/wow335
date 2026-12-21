"""Shadow Void centered on the healer. Compare first displacement and minimum tank gap after the cast."""
import gzip
import json
import math
import sys
from pathlib import Path


EDGE = 4 + 1.5  # enemy dynamic object radius plus unscaled player combat reach


def inspect(lane):
    guids = []
    for slot in (0, 1):
        with next((lane/'rosters').glob(f'*slot-{slot}.tsv')).open() as file:
            guids.append(next(line.split()[-1] for line in file if line.startswith('guid\t')))
    tank, priest = guids
    pos, windows = {}, []
    for row in gzip.open(lane/'events.tsv.gz', 'rt', errors='replace'):
        t, kind, src, dst, spell, _, amount, info = row.split('\t', 7)
        if src not in guids and dst != priest:
            continue
        t = int(t)
        if kind == 'spell' and spell == '59014' and dst == priest and 'dst=' in info:
            center = tuple(map(float, info.split('dst=')[1].split()[0].split(',')))
            if tank in pos:
                windows.append([t, center, math.dist(center, pos[tank]), None, 1000, 0, 0, 0])
        if info.startswith('pos:'):
            pos[src] = tuple(map(float, info[4:].split(',')[:3]))
        for w in windows[-2:]:
            if not 0 < t-w[0] <= 10000:
                continue
            if src == priest and info.startswith('pos:'):
                d = math.dist(w[1], pos[priest])
                if w[3] is None and d >= EDGE:
                    w[3] = round(pos[priest][2]-w[1][2], 2)
                if w[3] is not None and d < EDGE:
                    w[5] = 1
                w[4] = min(w[4], math.dist(pos[tank], pos[priest]))
            if dst == priest and kind == 'damage':
                if spell == '59014':
                    w[6] += int(amount)
                if spell in ('40504', '51917'):
                    w[7] += int(amount)
    for t, _, initial, dz, gap, back, dot, cleave in windows:
        print(*lane.parts[-2:], t, round(initial, 1), dz, round(gap, 1), back, dot, cleave)


root = Path(sys.argv[1])
for b in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
    for p in sorted((root/b).glob('realm*/terminal.json')):
        if json.loads(p.read_text())['scenario'].startswith('heroic-dtk-'):
            inspect(p.parent)
