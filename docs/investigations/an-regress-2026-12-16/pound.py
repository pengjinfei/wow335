"""Count boss cast windows (1 s samples), hits and successful movement in an actual Pound tick."""
from collections import Counter
import gzip
from pathlib import Path
import sys


def scan(lane):
    tank = prev = None
    casts = 0
    hits = []
    for row in gzip.open(lane/'events.tsv.gz','rt'):
        ms, kind, src, dst, spell, entry, amount, detail = row.split('\t',7)
        if detail.startswith('tank_state:'):
            tank = src
        if entry == '29120' and detail.startswith('unit:pos=') and 'casting=59433' in detail:
            if not prev or int(ms)-prev>2500:
                casts += 1
            prev = int(ms)
        if entry == '29120' and kind == 'spell' and spell == '59432' and dst != tank:
            hits.append((int(ms),dst))
    active, moves = set(), Counter()
    for line in gzip.open(lane/'Playerbots.txt.gz','rt', errors='replace'):
        name, _, event = line.rstrip().partition(' ')
        if 'dodge pound result=no_candidate' in line:
            moves['no_candidate'] += 1
        if 'dodge pound result=side' in line:
            moves['side'] += 1
        if event.startswith(("Multiplier anub'arak pound made action ", "Multiplier anub'arak movement made action ")):
            moves['blocked '+event.split('made action ')[1].removesuffix(' useless')] += 1
        if event == '--- AI Tick ---':
            active.discard(name)
        elif event == "T:anub'arak pound":
            active.add(name)
        elif name in active and event.startswith('A:') and event.endswith(' - OK'):
            action = event[2:-5]
            if action in ('reach melee','reach spell','reach party member to heal','follow',"anub'arak keep range","anub'arak dodge pound",'set behind'):
                moves[name+':'+action] += 1
    print('/'.join(lane.parts[-3:]), 'casts',casts,'nonTank',hits,'moves',dict(moves))


for arg in map(Path, sys.argv[1:]):
    for lane in sorted(arg.glob('realm*')) or [arg]:
        scan(lane)
