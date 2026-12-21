"""Spot repeated release of a camp while a combat flag persists. Counts are observations, not diagnoses."""
import gzip
import json
import re
import sys
from pathlib import Path


def inspect(lane):
    ok = b'dungeon run release group - OK'
    with gzip.open(lane / 'Playerbots.txt.gz') as f:
        log = f.read()
    if not log:
        return
    releases = log.count(ok)
    windows = re.split(rb'^dungeon-run bot=.*?(?:pull|skip) item=', log, flags=re.M)
    longest = max(part.count(ok) for part in windows)
    skips = sum(b'along=377 target=Spitting Cobra - hold never gathered' in part for part in windows)
    viper, observed, idle = set(), 0, 0
    if releases >= 10 or skips:
        for row in gzip.open(lane / 'events.tsv.gz'):
            if b'combat_holder:' in row and b'entry=29630 ' in row:
                viper.add(row.split(b'\t')[2])
            if b'tank_actions:' in row and ok in row:
                observed += 1
            if b'tank_state:' in row and b'combat=true ' in row and b'victim=0 ' in row:
                idle += 1
    print(*lane.parts[-2:], json.loads((lane/'terminal.json').read_text())['scenario'].split('-')[1],
          releases, longest, skips, len(viper), observed, idle, flush=True)


root = Path(sys.argv[1])
print('batch lane map releases maxBetweenPullSkip skip377 viper observed idle')
for b in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
    for p in sorted((root / b).glob('realm*/terminal.json')):
        if (p.parent / 'Playerbots.txt.gz').is_file():
            inspect(p.parent)
