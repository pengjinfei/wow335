import gzip, sys, math
for f in sys.argv[1:]:
    t0 = None; pos = {}; dmg = {}; last = {}
    rows = [l.rstrip('\n').split('\t') for l in gzip.open(f, 'rt')]
    for p in rows:
        if len(p) < 8: continue
        if p[1] == 'damage' and p[5] in ('36840', '36892', '36893') and t0 is None:
            t0 = int(p[0])
    if t0 is None: print(f, 'none'); continue
    for p in rows:
        if len(p) < 8: continue
        t = int(p[0])
        if p[1] == 'state' and p[7].startswith('pos:') and p[2] in ('1117','1118','1119','1120','1116') and t <= t0:
            x, y, z = map(float, p[7][4:].split(','))
            last[p[2]] = (x, y)
        if p[1] == 'damage' and p[5] in ('36840', '36892', '36893') and t0 <= t <= t0 + 60000 and p[3] != '1116':
            dmg[p[3]] = dmg.get(p[3], 0) + int(p[6])
    d = {k: round(math.hypot(v[0]-845, v[1]-70)) for k, v in sorted(last.items())}
    print(f.split('/')[-4], f.split('/')[-2], 't0=%ds' % (t0//1000), 'dist', d, 'dmg60k', {k: v//1000 for k, v in sorted(dmg.items())})
