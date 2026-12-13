"""Pack 1180 patrol pull in AK: where the patrol was when it engaged, distance to pack 1182, whether 1182 joined within
40 s, and deaths in the next 120 s."""
import gzip, sys, math
P = {'131939', '132052'}; P2 = {'131943', '131995', '132057'}; C2 = (462.7, -765.8)
for d in sys.argv[1:]:
    first = None; join = None; deaths = 0; tankpos = None
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8: continue
        t = int(p[0])
        if 'creature_engage' in p[7]:
            sid = p[7].split('spawn_id=')[1].split()[0] if 'spawn_id=' in p[7] else ''
            if sid in P and first is None:
                pos = p[7].split(' pos=')[1].split()[0].split(','); first = (t, float(pos[0]), float(pos[1]))
            elif sid in P2 and first and join is None and t - first[0] < 40000:
                join = (t - first[0]) / 1000
        elif p[1] == 'death' and first and 0 <= t - first[0] < 120000 and p[2] in ('1091','1092','1093','1094','1095'):
            deaths += 1
    if first:
        dist = math.hypot(first[1] - C2[0], first[2] - C2[1])
        print(f'{d}\tat=({first[1]:.0f},{first[2]:.0f})\tto1182={dist:.0f}\tjoin={join}\tdeaths120={deaths}')
    else:
        print(f'{d}\tno patrol engage')
