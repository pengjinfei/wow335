"""Reconstruct Lava Burst openings from last known threat, not from future damage."""
import gzip
import json
import math
import re
import sys
from pathlib import Path


def guid(lane, slot):
    with next((lane/'rosters').glob(f'*slot-{slot}.tsv')).open() as f:
        return next(line.split()[-1] for line in f if line.startswith('guid\t'))


def inspect(lane):
    tank, sham = guid(lane, 0), guid(lane, 4)
    snapshots, pending, rows = {}, {}, []
    pos = None
    spec = json.loads((lane/'terminal.json').read_text())['scenario'].split('-')[1]
    for line in gzip.open(lane/'events.tsv.gz', 'rt', errors='replace'):
        t, kind, src, dst, spell, entry, amount, info = line.split('\t', 7)
        t = int(t)
        if src == sham:
            if info.startswith('pos:'):
                pos = tuple(map(float, info[4:].split(',')[:3]))
            if kind == 'spell' and spell == '60043' and 'miss=0 ' in info and dst in snapshots and pos:
                last, victim, loc, threat = snapshots[dst]
                if victim == tank and tank in threat and t-last <= 1250:
                    gap = threat[tank]-threat[sham] if sham in threat else '-'
                    duration = int(info.split('cast_ms=')[1].split()[0])
                    pending[dst] = [t, dst, duration, round(math.dist(loc, pos), 1), gap, 0, 0, 0]
                else:
                    pending.pop(dst, None)
            if kind == 'damage' and spell == '60043' and dst in pending:
                p = pending[dst]
                if not p[5] and 0 <= t-p[0] <= 2000:
                    p[5] = int(amount)
                    rows.append(p)
        if info.startswith('unit:pos='):
            threat = {k:int(v) for k,v in re.findall(r't\d+=(\d+):(\d+)', info)}
            loc = tuple(map(float, info[9:].split()[0].split(',')))
            snapshots[src] = t, dst, loc, threat
        if src in pending and dst == sham:
            p = pending[src]
            if p[5] and 0 <= t-p[0] <= 2500:
                if info.startswith('unit:pos='):
                    p[6] = 1
                if kind == 'damage' and spell == '0':
                    p[7] += int(amount)
    for row in rows:
        print(*lane.parts[-2:], spec, *row)


root = Path(sys.argv[1])
for batch in sys.argv[2:]:
    for terminal in sorted((root/batch).glob('realm*/terminal.json')):
        inspect(terminal.parent)
