"""Who was nearest pack 1280 when it first engaged after 1182: member positions at that moment, distance of each to the
engaging 1280 unit, and the engaging unit's own position. Usage: chain1280_who.py <realm dirs...>"""
import gzip, re, sys, math
P1182 = {'131943', '131995', '132057'}; P1280 = {'131940', '131990', '131991', '132053'}
MEM = {'1091': 'tank', '1092': 'priest', '1093': 'rogue', '1094': 'mage', '1095': 'shaman'}
for d in sys.argv[1:]:
    pos = {}; t1182 = None; out = None
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8: continue
        if p[1] == 'state' and p[2] in MEM and p[7].startswith('pos:'):
            x, y, z = map(float, p[7][4:].split(',')); pos[p[2]] = (x, y, z)
        if 'creature_engage' not in p[7]: continue
        m = re.search(r'spawn_id=(\d+)', p[7]); s = m.group(1) if m else ''
        if s in P1182 and t1182 is None: t1182 = int(p[0])
        if s in P1280 and t1182 is not None and 0 <= int(p[0]) - t1182 < 30000:
            q = re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+)', p[7]); ux, uy = float(q.group(1)), float(q.group(2))
            v = re.search(r'victim=(\S+)', p[7]).group(1)
            ds = ' '.join(f"{MEM[g]}={math.hypot(a[0]-ux, a[1]-uy):.0f}" for g, a in sorted(pos.items()))
            out = f"{d}\t+{(int(p[0])-t1182)/1000:.0f}s\tunit=({ux:.0f},{uy:.0f}) spawn={s} victim={v}\t{ds}"
            break
    if out: print(out)
