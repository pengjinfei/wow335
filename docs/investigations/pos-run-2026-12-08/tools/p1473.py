import gzip, sys, re
# per run: first 15 s of the pack-1473 fight: FW/skeleton targets and party positions
f = sys.argv[1]
rows = []
for line in gzip.open(f, 'rt'):
    p = line.rstrip('\n').split('\t')
    if len(p) < 8: continue
    rows.append(p)
start = None
for p in rows:
    if p[1] == 'state' and p[7].startswith('unit:') and p[5] == '36841':
        m = re.search(r'pos=([-\d.]+),([-\d.]+)', p[7])
        x, y = float(m.group(1)), float(m.group(2))
        if 1045 < x < 1085 and -70 < y < -10 and 'combat=true' in p[7]:
            start = int(p[0]); break
if start is None:
    print('no fight'); sys.exit()
print('start', start // 1000)
for p in rows:
    t = int(p[0])
    if t < start - 6000 or t > start + 12000: continue
    if p[1] == 'state' and p[7].startswith('unit:') and p[5] in ('36841', '36877'):
        m = re.search(r'pos=([-\d.]+),([-\d.]+).*t1=(\d+):(\d+)(?: t2=(\d+):(\d+))?', p[7])
        if m: print(t // 1000, p[2], p[5], m.group(1), m.group(2), 't1', m.group(3), m.group(4), 't2', m.group(5), m.group(6))
    elif p[1] == 'state' and p[7].startswith('pos:') and p[2] in ('1116', '1117', '1118', '1119', '1120') and (t // 1000) % 3 == 0:
        print(t // 1000, p[2], p[7])
    elif p[1] == 'spell' and p[2] == '1116' and t >= start - 6000:
        print(t // 1000, 'TANKCAST', p[4], p[3])
