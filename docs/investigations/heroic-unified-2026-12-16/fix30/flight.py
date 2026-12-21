"""Thunderstorm impacts with a recent tank target, and another spell already flying at the same target."""
import gzip
import json
import sys
import re
from collections import defaultdict
from pathlib import Path


def inspect(lane):
    with next((lane / 'rosters').glob('*slot-0.tsv')).open() as roster:
        tank = next(row.split()[-1] for row in roster if row.startswith('guid\t'))
    with next((lane / 'rosters').glob('*slot-4.tsv')).open() as roster:
        data = dict(row.strip().split('\t', 1) for row in roster if '\t' in row.strip())
    assert data['spec'] == 'shaman_elemental'
    sham = data['guid'].split()[-1]
    casts, victims, pending = {}, {}, defaultdict(list)
    impacts = []
    total = low = casts_seen = 0
    for line in gzip.open(lane / 'events.tsv.gz', 'rt', errors='replace'):
        t, kind, src, dst, spell, _, amount, detail = line.split('\t', 7)
        t = int(t)
        if src == sham and detail.startswith('resource:') and 'in_combat=true alive=true' in detail:
            power, maximum = map(int, re.search(r'power=(\d+)/(\d+)', detail).groups())
            total += 1
            low += power * 5 < maximum
        if src == sham and kind == 'spell' and spell == '59159':
            casts_seen += 1
        if detail.startswith('unit:pos='):
            victims[src] = t, dst
            for hit in pending[src]:
                if dst == sham and t - hit[0] <= 2000:
                    hit[4] = 1
        if src == sham and kind == 'spell' and 'miss=0 ' in detail:
            casts[dst, spell] = t
        if kind != 'damage' or int(amount) <= 0:
            continue
        if dst == sham:
            for hit in pending[src]:
                if t - hit[0] <= 2000 and spell == '0':
                    hit[5] += int(amount)
        if src != sham:
            continue
        if spell == '59159':
            prior, victim = victims.get(dst, (0, None))
            if victim == tank and t - prior <= 1250:
                hit = [t, dst, amount, '-', 0, 0]
                impacts.append(hit)
                pending[dst] = [hit]
        elif (dst, spell) in casts:
            for hit in pending[dst]:
                if casts[dst, spell] < hit[0] < t and t-casts[dst, spell] <= 2000:
                    hit[3] = spell
    print(*lane.parts[-2:], 'mana', casts_seen, total, low, file=sys.stderr)
    for hit in impacts:
        print(*lane.parts[-2:], json.loads((lane/'terminal.json').read_text())['scenario'].split('-')[1], *hit)


root = Path(sys.argv[1])
for batch in sys.argv[2:]:
    for p in sorted((root/batch).glob('realm*/terminal.json')):
        inspect(p.parent)
