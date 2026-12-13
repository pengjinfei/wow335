"""Embrace of the Vampyr episodes (Taldaram casting 59513/55959 in unit state rows): duration, damage the group dealt to
Taldaram meanwhile, victim's drain ticks, and members over 40 yd from him when it began."""
import gzip, sys, math
for d in sys.argv[1:]:
    tal = None; eps = []; cur = None; pos = {}
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8: continue
        t = int(p[0])
        if p[1] == 'state' and p[5] == '29308' and p[7].startswith('unit:pos='):
            tal = p[2]; xy = p[7][9:].split()[0].split(','); tp = (float(xy[0]), float(xy[1]))
            casting = ' casting=59513' in p[7] or ' casting=55959' in p[7]
            if casting and cur is None:
                far = sum(1 for g, q in pos.items() if math.hypot(q[0]-tp[0], q[1]-tp[1]) > 40)
                cur = dict(t0=t, dmg=0, ticks=0, far=far)
            elif not casting and cur is not None:
                cur['dur'] = (t - cur['t0']) / 1000; eps.append(cur); cur = None
        elif p[1] == 'state' and p[2] in ('1091','1092','1093','1094','1095') and p[7].startswith('pos:'):
            xy = p[7][4:].split(','); pos[p[2]] = (float(xy[0]), float(xy[1]))
        elif cur is not None and p[1] == 'damage':
            if p[3] == tal and p[2] in ('1091','1092','1093','1094','1095'): cur['dmg'] += int(p[6])
            if p[4] in ('59513', '55959'): cur['ticks'] += 1
    for e in eps:
        print(f"{d}\tt={e['t0']//1000}\tdur={e.get('dur')}\tgroup_dmg={e['dmg']}\tticks={e['ticks']}\tfar40={e['far']}")
