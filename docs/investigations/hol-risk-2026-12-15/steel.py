"""Compare early player damage and non-tank melee from Hardened Steel Berserkers."""
import csv
import gzip
import re
import sys
from collections import defaultdict
from pathlib import Path


def scan(lines):
    players, first, mobs = set(), {}, {}
    tank = None
    hits, damage = defaultdict(list), defaultdict(list)
    for line in lines:
        t, k, s, d, p, e, v, x = line.rstrip('\n').split('\t', 7)
        if x.startswith('tank_state:'):
            tank = s
        elif x.startswith('pos:'):
            players.add(s)
        elif x.startswith('creature_engage:') and e == '28579':
            spawn = re.search(r'spawn_id=(\d+)', x)[1]
            mobs.setdefault(s, (spawn, int(t), d))
        elif k == 'damage' and int(v) > 0:
            if d in mobs and s in players:
                first.setdefault(d, s)
                damage[d].append((int(t), s, p))
            elif s in mobs and d in players and d != tank and p == '0':
                hits[s].append((int(t), d, int(v)))
    assert tank
    for guid, (spawn, t, d) in mobs.items():
        blows = hits[guid]
        burst = [(ts, who, sum(n for at, vict, n in blows if vict == who and ts <= at <= ts + 100),
                  sum(vict == who and ts <= at <= ts + 100 for at, vict, _ in blows)) for ts, who, _ in blows]
        at, who, amount, count = max(burst, key=lambda a: (a[3], a[2]), default=(0, '', 0, 0))
        prior = [(ms, spell) for ms, actor, spell in damage[guid] if actor == who and ms < at]
        yield [spawn, int(d != tank), int(first.get(guid, tank) != tank), len(blows), count, amount,
               at - t if who else '', who, prior[0][1] if prior else '', at - prior[0][0] if prior else '']


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('batch realm spawn open_nt first_nt hits burst damage delay_ms victim first_spell lead_ms'.split())
    for batch in map(Path, sys.argv[1:]):
        for p in sorted(batch.glob('realm*/events.tsv.gz')):
            with gzip.open(p, 'rt') as lines:
                for row in scan(lines):
                    out.writerow([batch.name, p.parent.name, *row])
