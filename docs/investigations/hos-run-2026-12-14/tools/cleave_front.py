"""Protector Cleave (42724) hits on non-tanks: count, damage, angle off the protector's facing, distance, per member."""
import gzip, sys, collections, math, re
by = collections.defaultdict(list)
for d in sys.argv[1:]:
    upos = {}; ppos = {}
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t'); t = int(r[0])
        if r[1] == 'state':
            if r[7].startswith('unit:pos=') and r[5] == '27983':
                m = re.match(r'unit:pos=([-\d.]+),([-\d.]+),([-\d.]+) o=([-\d.]+)', r[7]); upos[r[2]] = tuple(map(float, m.groups()))
            elif r[7].startswith('pos:') and r[2] in ('1141', '1142', '1143', '1144', '1145'):
                ppos[r[2]] = tuple(map(float, r[7][4:].split(',')))
        elif r[1] == 'damage' and r[5] == '27983' and r[4] == '42724' and r[3] != '1141' and r[2] in upos and r[3] in ppos:
            x, y, z, o = upos[r[2]]; vx, vy, vz = ppos[r[3]]
            a = (math.atan2(vy - y, vx - x) - o + math.pi) % (2 * math.pi) - math.pi
            by[r[3]].append((abs(math.degrees(a)), math.hypot(vx - x, vy - y), int(r[6])))
for v, l in sorted(by.items()):
    print(v, f"hits={len(l)} dmg={sum(x[2] for x in l)//1000}k front<60={sum(a < 60 for a, _, _ in l)} "
          f"60-90={sum(60 <= a < 90 for a, _, _ in l)} >=90={sum(a >= 90 for a, _, _ in l)} "
          f"median_dist={sorted(d for _, d, _ in l)[len(l) // 2]:.1f}")
