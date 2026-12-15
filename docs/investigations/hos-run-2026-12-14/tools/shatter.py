"""Krystallus (--count: per batch, stones and member pairs under 20 yd at the stone, healer pairs among them): member positions at each stone (50812 aura on) and pairwise distances; dmg of Shatter (50811/61547) per victim.
usage: shatter.py <realm dirs...>"""
import gzip, math, sys
count = '--count' in sys.argv
args = [a for a in sys.argv[1:] if a != '--count']
N = {'stones': 0, 'pairs20': 0, 'healer_pairs20': 0}
for d in args:
    pos = {}; stones = []; dmg = {}
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 8: continue
        t = int(r[0])
        if r[7].startswith('pos:') and r[2] in ('1141', '1142', '1143', '1144', '1145'):
            x, y, z = map(float, r[7][4:].split(',')[:3]); pos.setdefault(r[2], []).append((t, x, y))
        if r[4] == '50812' and r[7].startswith('aura:on') and r[2] == '1141':
            stones.append(t)
        if r[1] == 'damage' and r[4] in ('50811', '61547') and r[3] in ('1141','1142','1143','1144','1145'):
            dmg.setdefault(len(stones), {}).setdefault(r[3], 0); dmg[len(stones)][r[3]] += int(r[6] or 0)
    for i, t in enumerate(stones, 1):
        at = {m: min(ps, key=lambda q: abs(q[0] - t)) for m, ps in pos.items()}
        ms = sorted(at)
        near = {m: min(math.hypot(at[m][1]-at[o][1], at[m][2]-at[o][2]) for o in ms if o != m) for m in ms}
        for a in range(len(ms)):
            for b in range(a + 1, len(ms)):
                if math.hypot(at[ms[a]][1]-at[ms[b]][1], at[ms[a]][2]-at[ms[b]][2]) < 20:
                    N['pairs20'] += 1; N['healer_pairs20'] += '1142' in (ms[a], ms[b])
        N['stones'] += 1
        if not count: print(d, 'stone', i, '%.0f' % (t / 1000), 'nearest:', ' '.join('%s=%.1f' % (m[-1], near[m]) for m in ms),
              'shatter_dmg_k:', ' '.join('%s=%.1f' % (m[-1], v / 1000) for m, v in sorted(dmg.get(i, {}).items())))
if count: print(N)
