"""Per lane, measure the approach from Eck to the keystone, including abandoned pulls."""
import gzip
import json
import math
import sys
from pathlib import Path


def inspect(lane):
    with next((lane / 'rosters').glob('*slot-0.tsv')).open() as roster:
        tank = next(line.split()[-1] for line in roster if line.startswith('guid\t'))
    fish = first = None
    start = dead = rhino = 0
    n = evades = 0
    samples = []
    for line in gzip.open(lane / 'events.tsv.gz', 'rt', errors='replace'):
        t, kind, src, dst, _, _, _, detail = line.split('\t', 7)
        if kind != 'state':
            continue
        if detail.startswith('pos:'):
            samples.append((int(t), src, *map(float, detail[4:].split(',')[:3])))
        elif detail.startswith('creature_engage:'):
            if 'spawn_id=127106 ' in detail:
                fish = src
                if not n:
                    first, start = dst, int(t)
                n += 1
            elif 'spawn_id=127207 ' in detail and not rhino:
                rhino = int(t)
        elif src == fish:
            if detail.startswith('creature_evade:'):
                evades += 1
            if detail.startswith('unit:pos') and 'alive=false' in detail and not dead:
                dead = int(t)
    log = gzip.open(lane / 'Playerbots.txt.gz', 'rb').read()
    below = {}
    for t, who, x, y, z in samples:
        if not start or not start <= t <= rhino or who == tank:
            continue
        if math.hypot(x-1742, y-748) <= 1.5 and z < 110.76:
            below[who] = below.get(who, 0) + 1
    print(*lane.parts[-2:], n, evades, int(first == tank), int(0 < dead < rhino),
          int(b'skip item=58 along=1130' in log), int(b'skip item=59 along=1150' in log),
          int(b'pull item=59 along=1150' in log), max(below.values(), default=0),
          round((rhino-dead)/1000, 1) if dead and rhino else '-')


root = Path(sys.argv[1])
print('batch lane engages evades tankFirst deadBeforeRhino skip58 skip59 pull59 belowSamples secondsToRhino')
for b in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
    for p in sorted((root / b).glob('realm*/terminal.json')):
        if json.loads(p.read_text())['scenario'].startswith('heroic-gd-'):
            inspect(p.parent)
