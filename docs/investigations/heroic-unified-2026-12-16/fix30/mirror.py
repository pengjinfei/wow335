"""Compare positive melee hits on a mage in the two seconds either side of expected Mirror Image expiry."""
import gzip
import json
from pathlib import Path
import sys


def windows(lane):
    roster = next((lane / 'rosters').glob('*-slot-3.tsv')).read_text().splitlines()
    assert 'spec\tmage_fire' in roster
    mage = next(s.split()[-1] for s in roster if s.startswith('guid\t'))
    casts, on, off, hits, deaths, fade = [], [], [], [], [], []
    with gzip.open(lane / 'events.tsv.gz', 'rt') as stream:
        for line in stream:
            t, kind, src, dst, spell, entry, amount, detail = line.split('\t', 7)
            t = int(t)
            if kind == 'damage' and dst == mage and spell == '0' and int(amount) > 0 and entry != '0':
                hits.append((t, entry, int(amount)))
            if src != mage:
                continue
            if kind == 'spell' and spell == '55342':
                casts.append(t)
            if kind == 'state' and spell == '55342' and detail.startswith('aura:'):
                (on if detail.startswith('aura:on') else off).append(t)
            if kind == 'death':
                deaths.append(t)
            if kind == 'spell' and spell == '66':
                fade.append(t)
    for start in casts:
        end = start + 30000
        if not any(start <= x < start + 1500 for x in on):
            continue
        if not any(abs(x - end) <= 1250 for x in off) or t < end + 2000:
            continue
        if any(start <= x < end for x in deaths):
            continue
        before = sum(end - 2000 <= x < end for x, _, _ in hits)
        after = [(x-end, e, v) for x, e, v in hits if end <= x < end + 2000]
        first = after[0] if after else ('-', '-', '-')
        dead = int(any(end <= x < end + 2000 for x in deaths))
        invis = next((x-end for x in fade if start <= x < end), '-')
        yield start, before, len(after), *first, dead, invis


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane dungeon castMs before after firstMs entry amount dead invisMs'.replace(' ', '\t'))
    for batch in sys.argv[2:]:
        for path in sorted((root / batch).glob('realm*/terminal.json')):
            key = json.loads(path.read_text())['scenario'].split('-')[1]
            rows = list(windows(path.parent))
            if batch == 'hfull521' and path.parent.name == 'realm2':
                assert (380596, 0, 1, 560, '28684', 15786, 1, -880) in rows
            for row in rows:
                print(batch, path.parent.name, key, *row, sep='\t')
