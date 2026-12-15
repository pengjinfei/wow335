"""Tribunal protector waves: for each wave (protectors first seen within 2 s of each other), seconds to the tank's first
hit on any of them, whether a non-tank took protector melee/charge in the first 6 s, and tank spells in the first 3 s.
usage: waves.py <realm dirs...>"""
import gzip, sys, collections
tot = collections.Counter(); spells = collections.Counter()
for d in sys.argv[1:]:
    first = {}; rows = []
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 8: continue
        rows.append(r)
        for u, e in ((r[2], r[5]),):
            if e == '27983' and u not in first: first[u] = int(r[0])
        if r[1] == 'damage' and r[3] not in first and r[0]:
            pass
    # victims of protector damage are in r[3]; protector as dst: tank hits r[2]=='1141' and r[3] protector
    prot = set(first)
    for r in rows:
        if r[1] in ('damage', 'spell') and r[2] == '1141' and r[3] in prot and r[3] not in first:
            first[r[3]] = int(r[0])
    waves = []
    for u, t in sorted(first.items(), key=lambda x: x[1]):
        if waves and t - waves[-1][0] < 2500: waves[-1][1].add(u)
        else: waves.append([t, {u}])
    for t0, us in waves:
        tank = min([int(r[0]) for r in rows if r[1] == 'damage' and r[2] == '1141' and r[3] in us and int(r[0]) >= t0 - 2000] or [10**9])
        hit = any(r[1] == 'damage' and r[2] in us and r[3] in ('1142', '1143', '1144', '1145') and r[6] not in ('', '0')
                  and t0 <= int(r[0]) <= t0 + 6000 for r in rows)
        for r in rows:
            if r[1] == 'spell' and r[2] == '1141' and t0 - 1000 <= int(r[0]) <= t0 + 3000: spells[r[4]] += 1
        tot['waves'] += 1; tot['nontank_hit_6s'] += hit
        tot['tank_first_hit_le2s'] += (tank - t0) <= 2000
print(dict(tot)); print('tank spells around wave start:', spells.most_common(12))
