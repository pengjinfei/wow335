"""Pulls engaged while a member was left behind: per route pack, the first creature_engage, the tank's distance
to the farthest living member at that moment, and member deaths within 30 s.
Usage: leftbehind.py <route> <realm dirs...>"""
import gzip, math, re, sys
route = sys.argv[1]
spawn_pack = {}
for line in open(route):
    p = line.split()
    if p and p[0] == 'pack':
        m = re.search(r'spawns=([\d,]+)', line)
        if m:
            for s in m.group(1).split(','):
                spawn_pack[s] = p[1]
MEM = {'1091', '1092', '1093', '1094', '1095'}
tot = far = far_deaths = near_deaths = 0
for d in sys.argv[2:]:
    pos, dead, pulls, deaths = {}, set(), [], []
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8:
            continue
        t = int(p[0])
        if p[2] in MEM and p[7].startswith('pos:'):
            x, y, z = map(float, p[7][4:].split(','))
            pos[p[2]] = (x, y, z)
        elif p[1] == 'death' and p[2] in MEM:
            deaths.append(t); dead.add(p[2])
        elif p[1] == 'resurrect' and p[2] in MEM:
            dead.discard(p[2])
        elif 'creature_engage' in p[7]:
            m = re.search(r'spawn_id=(\d+)', p[7])
            pk = spawn_pack.get(m.group(1)) if m else None
            if pk and pk not in {q[1] for q in pulls} and '1091' in pos:
                tx = pos['1091']
                dist = max((math.dist(tx, v) for k, v in pos.items() if k != '1091' and k not in dead), default=0)
                pulls.append((t, pk, dist))
    for t, pk, dist in pulls:
        dn = sum(1 for x in deaths if t <= x <= t + 30000)
        tot += 1
        if dist > 60:
            far += 1; far_deaths += dn
            print(f'{d}\tpack={pk}\tt={t//1000}\tfarthest={dist:.0f}\tdeaths30={dn}')
        else:
            near_deaths += dn
print(f'TOTAL pulls={tot} far(>60yd)={far} deaths30_far={far_deaths} deaths30_near={near_deaths}')
