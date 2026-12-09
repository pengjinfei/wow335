# Joust length per run: first hostile minion/champion in combat -> stage-wide dismount (>=4 riders off within 3 s).
import gzip, sys, glob
for d in sys.argv[1:]:
    out = []
    for rd in sorted(glob.glob(d + '/realm*')):
        start = None; offs = []
        for line in gzip.open(rd + '/events.tsv.gz', 'rt'):
            f = line.rstrip('\n').split('\t')
            if len(f) < 8: continue
            t = int(f[0])
            if t > 300000: break
            if f[1] == 'state' and f[7].startswith('unit:') and 'combat=true' in f[7] and 'hostile=true' in f[7] \
                    and f[5] not in ('36558',) and start is None:
                start = t
            if f[1] == 'state' and f[4] == '67830' and f[7].startswith('aura:off'):
                offs.append(t)
        mass = [t for t in offs if sum(abs(t - u) <= 3000 for u in offs) >= 4]
        end = min(mass) if mass else None
        out.append('%s:%s' % (rd[-1], (end - start) // 1000 if start and end else '?'))
    print(d, ' '.join(out))
