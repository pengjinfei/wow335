"""Count decision logs, not successful arrivals. Pair with enemy, movement and damage samples."""
from collections import Counter
import gzip
import json
from pathlib import Path
import sys


def counters(lines):
    n = Counter()
    for line in lines:
        if line.startswith('tank face rejected contact '):
            n['reject'] += 1
            n['krik'] += ' entry=28684 ' in line
        elif line.startswith('melee flank '):
            n['moved'] += 1
            n['dtk'] += ' entry=27871 ' in line or ' entry=26621 ' in line
        elif line.startswith('heal reach ') and 'waiting for returning tank' in line:
            n['wait'] += 1
    return [n[k] for k in ('reject', 'krik', 'moved', 'dtk', 'wait')]


if __name__ == '__main__':
    assert counters(['tank face rejected contact bot=a entry=28684 point=0,0,0',
                     'melee flank bot=b entry=27871 fronts=4 remaining=0',
                     'heal reach bot=c waiting for returning tank hp=98.0']) == [1]*5
    print('batch lane dungeon reject krik moved dtk wait'.replace(' ', '\t'))
    for batch in sys.argv[2:]:
        for path in sorted((Path(sys.argv[1])/batch).glob('realm*/terminal.json')):
            with gzip.open(path.parent/'Playerbots.txt.gz', 'rt', errors='replace') as lines:
                print(batch, path.parent.name, json.loads(path.read_text())['scenario'].split('-')[1],
                      *counters(lines), sep='\t')
