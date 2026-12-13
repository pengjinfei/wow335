"""Flame sphere (Sear Beam 55927/59509) burn per AK run: hits on players, total damage, player-seconds hit by >=2
spheres at once, deaths whose last 3 s were mostly Sear Beam; Embrace (59513/55959) damage and deaths."""
import gzip, sys, collections
tot = collections.Counter()
for d in sys.argv[1:]:
    hits = dmg = 0; multi = collections.defaultdict(set); last = collections.defaultdict(list); deaths = emb = embd = 0
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 7: continue
        if p[1] == 'damage' and p[4] in ('59509', '55927') and int(p[3]) < 100000 and p[3] != '0':
            t = int(p[0]); hits += 1; dmg += int(p[6]); multi[(p[3], t // 1000)].add(p[2]); last[p[3]].append((t, int(p[6]), 's'))
        elif p[1] == 'damage' and p[4] in ('59513', '55959'):
            emb += int(p[6]); last[p[3]].append((int(p[0]), int(p[6]), 'e'))
        elif p[1] == 'death' and p[2] in last:
            t = int(p[0]); w = [x for x in last[p[2]] if t - 3000 <= x[0] <= t]
            s = sum(a for _, a, k in w if k == 's'); e = sum(a for _, a, k in w if k == 'e')
            if s > 3000: deaths += 1
            if e > 1000: embd += 1
    m = sum(1 for v in multi.values() if len(v) >= 2)
    tot.update(dict(runs=1, hits=hits, dmg=dmg, multi=m, deaths=deaths, emb=emb, embd=embd))
    print(f'{d}\thits={hits}\tdmg={dmg}\tmulti_s={m}\tsear_deaths={deaths}\tembrace_dmg={emb}\tembrace_deaths={embd}')
print('TOTAL', dict(tot))
