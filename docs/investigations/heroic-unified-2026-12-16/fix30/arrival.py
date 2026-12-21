"""Eck death to first hold arrival in Gundrak. Use the route's actual hold point as three arguments."""
import gzip
import json
import math
import sys
from pathlib import Path


def inspect(lane, point):
    with next((lane / 'rosters').glob('*slot-0.tsv')).open() as roster:
        tank = next(row.split()[-1] for row in roster if row.startswith('guid\t'))
    eck = arrive = ready = rhino = 0
    gaps = {}
    initial = None
    last = {}
    for line in gzip.open(lane/'events.tsv.gz', 'rt', errors='replace'):
        t, kind, src, dst, spell, entry, _, detail = line.split('\t', 7)
        if not eck and entry == '29932' and detail.startswith('unit:pos=') and 'alive=false' in detail:
            eck = int(t)
        if not eck:
            continue
        if detail.startswith('creature_engage:') and 'spawn_id=127207 ' in detail:
            rhino = int(t)
        if detail.startswith('pos:'):
            gaps[src] = math.dist(point, tuple(map(float, detail[4:].split(',')[:3])))
            if src == tank and not arrive and gaps[tank] <= 8:
                arrive = int(t)
            if arrive and initial is None and int(t) >= arrive + 800:
                initial = round(max(gaps.values()), 1)
            if arrive and src != tank and gaps[src] <= 8:
                last.setdefault(src, int(t))
            if arrive and not ready and len(last) == 4:
                ready = int(t)
        if rhino and int(t) > rhino + 5000:
            break
    if not eck or not rhino:
        return
    log = gzip.open(lane/'Playerbots.txt.gz', 'rb').read()
    print(*lane.parts[-2:], int(b'along=1130 target=Drakkari Frenzy - hold never gathered' in log),
          round((arrive-eck)/1000, 2) if arrive else '-', initial,
          round((ready-arrive)/1000, 2) if ready else '-', round((rhino-eck)/1000, 2))


root = Path(sys.argv[1])
point = tuple(map(float, sys.argv[2:5]))
assert len(point) == 3
for batch in sys.argv[5:]:
    for p in sorted((root/batch).glob('realm*/terminal.json')):
        if json.loads(p.read_text())['scenario'].startswith('heroic-gd-'):
            inspect(p.parent, point)
