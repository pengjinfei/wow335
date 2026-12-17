"""First simultaneous combat frame for packs 627 and 655. Retrospective samples, not movement intent."""
import csv
import gzip
import re
import sys
from collections import defaultdict
from pathlib import Path

packs = {126953: 627, 126963: 627, 126964: 627, 126954: 655, 126955: 655}


def scan(lines):
    tank = None
    groups, y = {}, {}
    attacks, combat = defaultdict(list), defaultdict(set)
    pulls, patrol = [], []
    for line in lines:
        t, kind, src, dst, spell, entry, amount, info = line.rstrip('\n').split('\t', 7)
        t = int(t)
        if info.startswith('tank_state:'):
            tank = src
        elif info.startswith('route_progress:') and float(info.split('=')[1].split()[0]) >= 780:
            break
        elif src == tank and info.startswith('pos:'):
            y[t] = float(info.split(',')[1])
        elif info.startswith('creature_engage:'):
            group = packs.get(int(re.search(r'spawn_id=(\d+)', info)[1]))
            if group:
                groups[src] = group
                (pulls if group == 627 else patrol).append((t, src, dst))
        elif src in groups and info.startswith('unit:') and 'alive=true combat=true' in info:
            combat[groups[src]].add(t)
        elif kind == 'spell' and src == tank and spell in ('48827', '62124'):
            attacks[dst].append(t)
    common = combat[627] & combat[655]
    assert tank and y
    if not common:
        return [0]
    start = min(common)
    # A distinct second pull needs a break in combat. Use the first 627 engage in the current sequence.
    hits = [h for h in pulls if h[0] <= start]
    last = hits[-1][0]
    for t, _, _ in reversed(hits[:-1]):
        ticks = sorted([t, *(s for s in combat[627] if t < s < last), last])
        if any(b - a > 2000 for a, b in zip(ticks, ticks[1:])):
            break
        last = t
    first = next(t for t, _, _ in patrol if t <= start)
    cast = any(abs(t - sec) <= 100 for t, src, _ in hits if last <= t <= last + 100
               for sec in attacks[src])
    track = [pos for t, pos in y.items() if last <= t <= start]
    down = next((k for k, pos in enumerate(track) if pos <= -208), None)
    up = down is not None and any(pos > -205 for pos in track[down + 1:])
    return [len(common), start, last, first, int(cast), int(down is not None), int(up),
            min(track, default=''), max(track, default='')]


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('batch realm frames first_ms engage627_ms initial655_ms tank_spell down up min_y max_y'.split())
    for batch in map(Path, sys.argv[1:]):
        for run in sorted(batch.glob('realm*')):
            with gzip.open(run / 'events.tsv.gz', 'rt') as lines:
                row = scan(lines)
            out.writerow([batch.name, run.name, *row, *([''] * (9 - len(row)))])
