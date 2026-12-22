"""Was the last successful tank action before a logged LOS loss a facing move?"""
from collections import Counter
import gzip
import json
from pathlib import Path
import re
import sys


def scan(path):
    prev = {}
    moves = drops = 0
    entries = Counter()
    with gzip.open(path, 'rt', errors='replace') as stream:
        for line in stream:
            if line.endswith(' - OK\n') and ' A:' in line:
                bot, action = line.rstrip().split(' A:', 1)
                prev[bot] = action == 'tank face - OK'
                moves += prev[bot]
            elif line.startswith('drop target bot=') and 'los=false' in line:
                m = re.search(r'bot=(\S+) kept off entry=(\d+)', line)
                if m:
                    drops += 1
                    if prev.pop(m[1], False):
                        entries[m[2]] += 1
    return moves, drops, entries


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane dungeon faceOK losDrops afterFace entries'.replace(' ', '\t'))
    for batch in sys.argv[2:]:
        for p in sorted((root / batch).glob('realm*/terminal.json')):
            moves, drops, entries = scan(p.parent / 'Playerbots.txt.gz')
            if batch == 'hfull521' and p.parent.name == 'realm2':
                assert entries['28684'] == 2
            print(batch, p.parent.name, json.loads(p.read_text())['scenario'].split('-')[1],
                  moves, drops, sum(entries.values()), ','.join(entries.elements()) or '-', sep='\t')
