"""Per protector wave: the first victim's distance from the room hold (915,355) and the tank's, against the damage
that wave's protectors do to non-tanks in the 10 s after it engages.  usage: python3 tools/tribunal_wave_dist.py <batch>/realm*"""
import gzip, sys, math, collections
HOLD = (915.0, 355.0); NAMES = {'Wxiwgdanfive': '1141', 'Wxiwgdbnfive': '1142', 'Wxiwgdcnfive': '1143',
                                'Wxiwgddnfive': '1144', 'Wxiwgdenfive': '1145'}
buckets = collections.defaultdict(lambda: [0, 0, 0])
for d in sys.argv[1:]:
    pos = {}; waves = []; dmg = []
    with gzip.open(d + '/events.tsv.gz', 'rt') as f:
        for line in f:
            c = line.rstrip('\n').split('\t')
            if len(c) < 8: continue
            t = int(c[0])
            if c[7].startswith('pos:') and c[2] in NAMES.values():
                x, y, _ = map(float, c[7][4:].split(',')); pos[c[2]] = (x, y)
            elif c[7].startswith('creature_engage') and c[5] == '27983':
                v = NAMES.get(c[7].split('victim=')[1].split()[0])
                if v and (not waves or t - waves[-1][0] > 10000) and v in pos and '1141' in pos:
                    waves.append((t, math.dist(pos[v], HOLD), math.dist(pos['1141'], HOLD), set()))
                if waves and t - waves[-1][0] <= 10000:
                    waves[-1][3].add(c[2])
            elif c[1] == 'damage' and c[5] == '27983' and c[3] in ('1142', '1143', '1144', '1145'):
                dmg.append((t, c[2], int(c[6] or 0)))
    for t0, vd, td, ids in waves:
        hit = sum(a for t, s, a in dmg if s in ids and t0 <= t <= t0 + 10000)
        key = ('victim<15' if vd < 15 else 'victim15-30' if vd < 30 else 'victim>=30',
               'tank<15' if td < 15 else 'tank>=15')
        b = buckets[key]; b[0] += 1; b[1] += hit; b[2] += hit > 15000
for k in sorted(buckets):
    n, s, big = buckets[k]
    print(k, f'waves={n} mean_nontank_dmg={s / n / 1000:.1f}k waves>15k={big}')
