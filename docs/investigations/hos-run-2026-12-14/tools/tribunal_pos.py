"""Median position of each member while Tribunal protectors are hitting (first to last protector hit)."""
import gzip, sys, statistics as st, collections
for d in sys.argv[1:]:
    rows = [l.rstrip('\n').split('\t') for l in gzip.open(d + '/events.tsv.gz', 'rt')]
    prot = [int(r[0]) for r in rows if r[1] == 'damage' and r[5] == '27983']
    if not prot:
        print(d, 'no protectors'); continue
    a, b = min(prot), max(prot)
    pos = collections.defaultdict(list)
    for r in rows:
        if r[1] == 'state' and r[7].startswith('pos:') and a <= int(r[0]) <= b and r[2].isdigit() and int(r[2]) < 1200:
            x, y, z = map(float, r[7][4:].split(','))
            pos[int(r[2])].append((x, y))
    print(d, f"{a//1000}-{b//1000}s", ' '.join(f"{m}:({st.median(p[0] for p in v):.0f},{st.median(p[1] for p in v):.0f})"
                                            for m, v in sorted(pos.items())))
