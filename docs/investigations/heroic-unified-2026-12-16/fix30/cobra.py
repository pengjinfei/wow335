"""Match early Avenger's Shield effects to the pull of spawn 127019."""
from pathlib import Path
import gzip
import sys


def inspect(lane):
    start = cobra = None
    aura = damage = 0
    with gzip.open(lane/'events.tsv.gz', 'rt', errors='replace') as events:
        for line in events:
            t, kind, src, dst, spell, _, value, x = line.split('\t', 7)
            if not start and x.startswith('creature_engage:') and 'spawn_id=127019 ' in x:
                start, cobra = int(t), src
            if not start:
                continue
            if int(t) > start+10000:
                break
            if spell == '48827':
                if src == cobra and x.startswith('aura:on'):
                    aura = 1
                if dst == cobra and kind == 'damage' and int(value)>0:
                    damage = 1
    assert start, lane
    return damage, aura


if __name__ == '__main__':
    root = Path(sys.argv[1])
    for line in sys.stdin:
        row = line.strip().split('\t')
        if row[2] == '377':
            print(row[0], row[1], row[10], row[14], *inspect(root/row[0]))
