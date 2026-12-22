"""Damage to the rogue from the three Ghoul Tormentors in the first group."""
import gzip
import json
from pathlib import Path
import re
import sys


def inspect(lane):
    def player(slot):
        path = next((lane / 'rosters').glob(f'*-slot-{slot}.tsv'))
        return next(line.split()[-1] for line in path.read_text().splitlines() if line.startswith('guid\t'))

    tank, rogue = player(0), player(2)
    hits, casts, deaths = [], set(), set()
    with gzip.open(lane / 'events.tsv.gz', 'rt') as stream:
        for line in stream:
            t, kind, src, dst, spell, _, value, detail = line.split('\t', 7)
            if kind == 'death' and src == rogue:
                deaths.add((int(t), dst))
            if spell != '51917' or not re.search(r'spawn_id=12760[689]\b', detail):
                continue
            if kind == 'spell' and dst == tank:
                casts.add((int(t), src))
            if kind == 'damage' and dst == rogue and int(value) > 0:
                hits.append((int(t), src, int(value)))
    return [len(casts), len(hits), sum((t, s) in casts for t, s, _ in hits), sum(v for _, _, v in hits),
            sum((t, s) in deaths for t, s, _ in hits)]


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane tankCasts rogueHits matchedTank damage lethalSameMs'.replace(' ', '\t'))
    for p in sorted(root.glob('*/realm*/terminal.json')):
        lane = p.parent
        if len(sys.argv) > 2 and lane.parent.name not in sys.argv[2:]:
            continue
        if not (lane.parent / 'closure.json').exists() or json.loads(p.read_text())['scenario'] != 'heroic-dtk-run-h5g':
            continue
        if not (lane / 'events.tsv.gz').is_file():
            continue
        row = inspect(lane)
        if lane.parent.name == 'wfull523' and lane.name == 'realm1':
            assert row[1:] == [4, 4, 26108, 1]
        print(lane.parent.name, lane.name, *row, sep='\t')
