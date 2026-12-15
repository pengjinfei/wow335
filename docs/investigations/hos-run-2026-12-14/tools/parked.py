"""Tribunal stormcallers (27984): bolts (59863/12167 cast starts) on non-tanks, split by the stormcaller's distance to the
room hold (915,355) at cast time: <=20, 20-35, >35 yd; plus the longest stretch a stormcaller beyond 20 yd went
untouched by players while casting at non-tanks.  usage: parked.py <realm dirs...>"""
import gzip, sys, math, collections
c = collections.Counter(); worst = []
for d in sys.argv[1:]:
    pos = {}; ent = {}; last_hit = {}; first_cast = {}
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 8: continue
        t = int(r[0])
        if r[7].startswith('unit:pos='):
            x, y = r[7][9:].split(',')[:2]; pos[r[2]] = (float(x), float(y))
        if r[5] == '27984': ent[r[2]] = 1
        if r[1] == 'damage' and r[3] in ent and r[2] in ('1141', '1142', '1143', '1144', '1145') and r[6] not in ('', '0'):
            last_hit[r[3]] = t; first_cast.pop(r[3], None)
        if r[1] == 'spell' and r[5] == '27984' and r[4] in ('59863', '12167') and r[3] in ('1142', '1143', '1144', '1145'):
            p = pos.get(r[2])
            dd = math.hypot(p[0] - 915, p[1] - 355) if p else -1
            c['<=20' if 0 <= dd <= 20 else '20-35' if dd <= 35 else '>35' if dd > 35 else 'nopos'] += 1
            if dd > 20:
                s = first_cast.setdefault(r[2], max(t, last_hit.get(r[2], 0)))
                worst.append((t - s, d, r[2]))
best = {}
for g, d, u in worst: best[(d, u)] = max(best.get((d, u), 0), g)
print(dict(c), 'untouched>=10s:', sum(1 for v in best.values() if v >= 10000), 'max', max(best.values() or [0]) // 1000, 's')
