"""Krystallus fight (boss 27977 in combat): member-seconds farther than 40 yd (3D) from the priest (1142), per run."""
import gzip, sys, collections, math
for d in sys.argv[1:]:
    pos = collections.defaultdict(dict); fight = set()
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        r = l.rstrip('\n').split('\t')
        if r[1] != 'state': continue
        s = int(r[0]) // 1000
        if r[5] == '27977' and 'combat=true' in r[7]: fight.add(s)
        elif r[7].startswith('pos:') and r[2] in ('1141', '1142', '1143', '1144', '1145'):
            pos[s][r[2]] = tuple(map(float, r[7][4:].split(',')))
    far = collections.Counter(); worst = collections.Counter()
    for s in sorted(fight):
        p = pos.get(s, {}); h = p.get('1142')
        if not h: continue
        for m, q in p.items():
            if m == '1142': continue
            if math.dist(h, q) > 40: far[m] += 1
    print(d, f"fight={len(fight)}s", ' '.join(f"{m}:{n}" for m, n in sorted(far.items())) or '-')
