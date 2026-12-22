"""Longest non-combat engine streak while Krik'thir still targets the tank."""
import gzip
import json
from math import dist
from pathlib import Path
import sys

from face_los import scan


def inspect(lane):
    roster = next((lane / 'rosters').glob('*slot-0.tsv'))
    tank = next(s.split()[-1] for s in roster.read_text().splitlines() if s.startswith('guid\t'))
    _, _, entries = scan(lane / 'Playerbots.txt.gz')
    samples, casts, longest, streak = 0, [], [], []
    boss = pos = None
    with gzip.open(lane / 'events.tsv.gz', 'rt') as stream:
        for line in stream:
            ms, kind, src, dst, spell, entry, _, detail = line.split('\t', 7)
            t = int(ms)
            if entry == '28684' and detail.startswith('unit:pos='):
                boss = t, dst, tuple(map(float, detail[9:].split()[0].split(',')))
            if src != tank:
                continue
            if detail.startswith('pos:'):
                pos = tuple(map(float, detail[4:].split(',')))
            if spell == '48785' and kind == 'spell':
                casts.append(t)
            if not detail.startswith('tank_state:'):
                continue
            if not (boss and 0 <= t - boss[0] < 1250 and boss[1] == tank and pos):
                streak = []
                continue
            samples += 1
            if not (detail.startswith('tank_state:engine=1 combat=true alive=true') and 'victim=0 ' in detail):
                streak = []
                continue
            if streak and t - streak[-1][0] > 1500:
                streak = []
            streak.append((t, dist(boss[2], pos)))
            if len(streak) > len(longest):
                longest = streak
    row = [entries['28684'], samples, len(longest)]
    if not longest:
        return row + ['-'] * 4
    distances = [v for _, v in longest]
    flashes = sum(longest[0][0] <= x <= longest[-1][0] + 1000 for x in casts)
    return row + [longest[0][0], round(min(distances), 2), round(max(distances), 2), flashes]


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane faceDrop samples maxNC startMs minDist maxDist flashes'.replace(' ', '\t'))
    for p in sorted(root.glob('*/realm*/terminal.json')):
        lane = p.parent
        if len(sys.argv) > 2 and lane.parent.name not in sys.argv[2:]:
            continue
        if not (lane.parent / 'closure.json').exists() or json.loads(p.read_text())['scenario'] != 'heroic-an-run-h5g':
            continue
        if not all((lane / f).is_file() for f in ('Playerbots.txt.gz', 'events.tsv.gz')):
            continue
        row = inspect(lane)
        if lane.parent.name == 'hfull521' and lane.name == 'realm2':
            assert row[0] == 2 and row[2:] == [12, 392976, 2.29, 2.34, 10]
        print(lane.parent.name, lane.name, *row, sep='\t')
