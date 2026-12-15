"""At each protector wave (first creature_engage of a 27983 group), each member's distance from the room hold
(915,355) and from the tank; and the wave's first victim.  usage: python3 tools/tribunal_drift.py <batch>/realm*"""
import gzip, sys, math, collections
HOLD = (915.0, 355.0)
rows = collections.Counter(); far = collections.Counter(); waves = 0; nt = 0; nt_far = 0
for d in sys.argv[1:]:
    pos = {}; last_wave = -1e9
    with gzip.open(d + '/events.tsv.gz', 'rt') as f:
        for line in f:
            c = line.rstrip('\n').split('\t')
            if len(c) < 8: continue
            t = int(c[0])
            if c[7].startswith('pos:') and c[2] in ('1141', '1142', '1143', '1144', '1145'):
                x, y, _ = map(float, c[7][4:].split(','))
                pos[c[2]] = (x, y)
            elif c[7].startswith('creature_engage') and c[5] == '27983' and t - last_wave > 10000:
                last_wave = t; waves += 1
                victim = c[7].split('victim=')[1].split()[0]
                tank = pos.get('1141')
                out = []
                for m in ('1141', '1142', '1143', '1144', '1145'):
                    if m in pos:
                        dh = math.dist(pos[m], HOLD); rows[m] += 1
                        if dh > 20: far[m] += 1
                        out.append(f'{m}:{dh:.0f}')
                is_nt = victim != 'Wxiwgdanfive'
                nt += is_nt
                print(d, t // 1000, 'victim', victim, ' '.join(out))
print('waves', waves, 'first victim non-tank', nt)
print('members >20 yd from hold at wave:', {m: f'{far[m]}/{rows[m]}' for m in sorted(rows)})
