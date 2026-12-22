"""First contact with patrol 394 during the first ten seconds of pulling the single cobra."""
import contextlib
import gzip
import io
import json
from pathlib import Path
import sys

from openings import inspect


def contact(lane, spawns):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        inspect(lane, 'gd', spawns)
    return next((s.split() for s in out.getvalue().splitlines() if s.split()[14] == '1'), None)


def movement(lane):
    active = moved = False
    with gzip.open(lane / 'Playerbots.txt.gz', 'rt', errors='replace') as log:
        for line in log:
            if 'pull item=' in line and 'along=377 target=Spitting Cobra' in line:
                active = True
            if active and 'A:reach party member to heal - OK' in line:
                moved = True
            if active and 'pull hold released:' in line:
                return int(moved)
    return '-'


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane gapMs first quiet healMoveBeforeRelease damage3 hp5'.replace(' ', '\t'))
    for p in sorted(root.glob('*/realm*/terminal.json')):
        lane = p.parent
        if len(sys.argv) > 2 and lane.parent.name not in sys.argv[2:]:
            continue
        if not (lane.parent / 'closure.json').exists() or json.loads(p.read_text())['scenario'] != 'heroic-gd-run-h5g':
            continue
        if not all((lane / f).is_file() for f in ('Playerbots.txt.gz', 'events.tsv.gz')):
            continue
        cobra, patrol = contact(lane, {127019}), contact(lane, {127045, 127058})
        if not cobra or not patrol:
            continue
        gap = int(patrol[3]) - int(cobra[3])
        move = movement(lane) if 0 <= gap < 10000 else '-'
        if lane.parent.name == 'wfull522' and lane.name == 'realm2':
            assert (gap, patrol[5], patrol[6], move) == (4858, 'priest', '0', 1)
        print(lane.parent.name, lane.name, gap, patrol[5], patrol[6], move, *patrol[19:21], sep='\t')
