"""Tribunal layout during wave activity (an add acted in the last 5 s): tank to the stair's foot (925, 367), each
ranged/healer to the tank, share of that time within 11 yd of the tank (the Cleave chain), and Cleave splashes off a
tank-targeted Cleave on ranged/healers. Usage: layout.py hN/realm* ..."""
import gzip, sys, math, re, collections
FX, FY = 925, 367
tf = []; sep = collections.defaultdict(list); splash = 0; rogue = 0
for d in sys.argv[1:]:
    al = None; last = -1e9; pos = {}; groups = collections.defaultdict(list)
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 8: continue
        if r[1] == 'damage' and r[4] == '42724' and r[5] == '27983': groups[(r[0][:-2], r[2])].append(r[3])
        if r[7].startswith('route_progress'):
            m = re.search(r'along=(\d+)', r[7]); al = m.group(1) if m else al
        if r[5] in ('27983', '27984', '27985'): last = int(r[0])
        if al != '1861' or int(r[0]) - last > 5000 or r[1] != 'state' or not r[7].startswith('pos:'): continue
        p = tuple(map(float, r[7][4:].split(',')[:2])); pos[r[2]] = p
        if r[2] == '1141': tf.append(math.dist(p, (FX, FY)))
        elif r[2] in ('1142', '1144', '1145') and '1141' in pos: sep[r[2]].append(math.dist(p, pos['1141']))
    splash += sum(1 for g in groups.values() if '1141' in g for v in g if v in ('1142', '1144', '1145'))
    rogue += sum(1 for g in groups.values() if '1141' in g for v in g if v == '1143')
q = lambda a, p: sorted(a)[int(p * len(a))] if a else float('nan')
print('tank to stair foot p25/p50/p75', [round(q(tf, x), 1) for x in (.25, .5, .75)], '| splash on ranged/healer', splash, 'on rogue', rogue)
for k in sorted(sep):
    a = sep[k]
    print(' ', k, 'to tank p25/p50/p75', [round(q(a, x), 1) for x in (.25, .5, .75)], '<11yd', f"{sum(v < 11 for v in a) / len(a):.0%}")
