"""Retain reproducible short tables for rounds 41–46. See OFFLINE-round46.md for the selection limits."""
from collections import Counter
from pathlib import Path
import sys

base = Path(sys.argv[1])


def rows(name):
    return [line.split() for line in (base/name).read_text().splitlines()]


def keep(name, header, data):
    assert all(len(row) == len(header) for row in data)
    Path(name).write_text(''.join('\t'.join(row)+'\n' for row in [header] + data))


header, *contacts = rows('contacts')
assert len({tuple(row[:2]) for row in contacts}) == 132
focus = [r for r in contacts if r[14] == '1']
assert len(focus) == 58 and Counter(r[4] for r in focus) == {'127057':34, '127063':21, '127053':3}
keep('first699.tsv', header, focus)
before = [r for r in contacts if r[6] == '1' and r[5] != 'paladin' and r[11] == '-' and
          r[16] == r[17] and 0 < float(r[16]) <= 19 and r[18] == '0' and r[4] != '127046'
          and int(r[7]) <= 1000 and '-' not in r[21:23]]
assert len(before) == 85 and sum(float(r[21]) < .5 for r in before) == 71
assert sum(float(r[20]) < 50 for r in before) == 16
screen = [r for r in before if float(r[10]) > 4]
assert len(screen) == 46 and len({tuple(r[:2]) for r in screen}) == 40
assert sum(int(r[19]) > 0 for r in screen) == 33
assert sum(float(r[20]) < 50 for r in screen) == 12
assert sum(float(r[21]) < .5 and float(r[20]) < 50 for r in screen) == 11
keep('contact-risk.tsv', header, screen)

pulls = rows('pulls')
repeats = [r for r in pulls if r[0].endswith('n10') and int(r[3]) > 1]
assert len(repeats) == 238 and sum(int(r[6]) for r in repeats) == 155
assert not any(int(r[9]) for r in pulls if r[0].endswith('n10'))
miss = [r for r in repeats if r[5:8] == ['1','0','1']]
assert Counter(r[11] for r in miss if int(r[8])) == {'reached': 11, 'not-coming': 2}
assert len(miss) == 18 and all(r[13] == '1' for r in miss)
assert sum(int(r[8]) > 0 for r in miss) == 13 and sum(r[12] == '0' for r in miss) == 1
keep('pull-review.tsv', 'batch lane along request progress start action end losChecks sidestep target reason engagedMs sameName'.split(), miss)
bridge = rows('bridge')
recent = [r for r in bridge if r[0][1:] in ('n9','n10')]
assert sum(r[2] == 'all' and r[4] == '5' for r in recent) == 15
low = [r for r in recent if r[2] != 'all']
assert len(low) == 9 and len({tuple(r[:2]) for r in low}) == 4
assert all(r[5] == '0' and r[14] == '-' for r in low)
keep('bridge-low.tsv', 'batch lane role firstMs relativeMs afterLanding samples combat x y z lastZ tankTargetEntry tankMeleeAgoMs casts'.split(), low)
print('132 runs checked, 58 first contacts at 699, 46 proximity candidates, 18 pull intervals, 9 low tracks')
