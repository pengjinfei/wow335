"""First watcher pull: front-running members, isolated skirmisher damage, Backstab and Fixate."""
import gzip
from math import dist
from pathlib import Path
import sys


def scan(lane):
    start = tank = mob = None
    positions = {}
    far = back = damage = isolated = 0
    locked = []
    for row in gzip.open(lane/'events.tsv.gz', 'rt'):
        ms, kind, src, dst, spell, entry, amount, text = row.split('\t', 7)
        t = int(ms)/1000
        if text.startswith('tank_state:'):
            tank = src
        if text.startswith('creature_engage:') and 'spawn_id=12762 ' in text and not start:
            start, mob = t, src
        if not start:
            continue
        if t > start+35:
            break
        if text.startswith('pos:'):
            x,y,z = positions[src] = tuple(map(float,text[4:].split(',')))
            if 5 <= t-start < 12 and src != tank and y < 715:
                far += 1
        if src != mob or dst == tank:
            continue
        if kind == 'spell' and spell == '52536':
            locked.append(dst)
        if kind == 'damage' and int(amount):
            damage += int(amount)
            back += spell == '52540'
            if tank in positions and dst in positions and dist(positions[tank], positions[dst]) > 20:
                isolated += int(amount)
    print('/'.join(lane.parts[-3:]), 'engage', start, 'y<715',far,'fixate',locked,
          'nonTank',damage,'gap>20', isolated,'backstab',back)


for arg in map(Path,sys.argv[1:]):
    for lane in sorted(arg.glob('realm*')) or [arg]:
        scan(lane)
