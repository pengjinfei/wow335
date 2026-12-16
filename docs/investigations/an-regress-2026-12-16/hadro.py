"""Audit crusher pulls, early contact, Righteous Defense and incoming mobs by GUID."""
from collections import Counter
import gzip
from math import dist
from pathlib import Path
import sys

END = (530.42,560.003,733.225)
MOBS = {'29062','29063','29064','29096','29097','29098'}


def scan(lane):
    pulls, dead, reinforcements, rd = {}, {}, {}, Counter()
    start = contact = near = tank = boss = pos = killed = None
    members = set()
    early = 0
    engaged, taunts = {}, {}
    for row in gzip.open(lane/'events.tsv.gz','rt'):
        t, kind, src, dst, spell, entry, amount, text = row.split('\t',7)
        t = int(t)/1000
        if text.startswith('tank_state:'):
            tank = src
        if text.startswith('resource:'):
            members.add(src)
        if kind == 'spell' and spell in ('31789','31790','31980'):
            rd[spell] += 1
        if kind == 'spell' and src == tank and spell == '62124':
            taunts.setdefault(dst, t)
        if entry == '28922':
            if text.startswith('creature_engage:'):
                start = start or t
                pulls.setdefault(src, dst)
                engaged.setdefault(src, t)
            if 'alive=false' in text:
                dead.setdefault(src,t)
        if not start:
            continue
        if not near and entry in MOBS and kind=='damage' and dst in members:
            early += int(amount)
        if entry in MOBS and text.startswith('creature_engage:'):
            reinforcements.setdefault(src,t)
        if entry == '28921' and text.startswith('unit:pos='):
            if 'alive=false' in text:
                killed = killed or t
            boss = src
            pos = tuple(map(float,text[9:].split()[0].split(',')))
            if not near and dist(pos, END) < 6:
                near = t
        if not contact and src in members and dst == boss and kind in ('damage','spell'):
            contact = (round(t-start,1),src,spell,round(dist(pos,END),1))
    blocked = skipped = splash = 0
    if (lane/'Playerbots.txt.gz').exists():
        for line in gzip.open(lane/'Playerbots.txt.gz','rt', errors='replace'):
            blocked += 'Multiplier hadronox walk made action dungeon run advance useless' in line
            splash += 'Multiplier hadronox walk made action' in line and 'dungeon run advance' not in line
            skipped += 'skip item=' in line and 'along=440 ' in line
    opened = [int(guid in taunts and abs(taunts[guid]-t) < .1) for guid,t in engaged.items()]
    lag = round(near-max(dead.values()),1) if near and len(dead)==3 else None
    print('/'.join(lane.parts[-3:]), 'RD 31789/31790/31980',*(rd[s] for s in ('31789','31790','31980')),
          'wait',blocked,'skip',skipped,'crusher',len(pulls),'offtank',sum(d!=tank for d in pulls.values()),'thirdDeadToNear',lag,
          'firstHit(+s,src,id,lastDist)', contact,'early',early,'splash',splash,'adds',len(reinforcements),'afterNear+20',
          sum(t>near+20 for t in reinforcements.values()) if near else None,
          'open62124', ''.join(map(str,opened)), 'lastAddToKill', round(killed-max(reinforcements.values()),1) if killed and reinforcements else None)


for arg in map(Path,sys.argv[1:]):
    for lane in sorted(arg.glob('realm*')) or [arg]:
        scan(lane)
