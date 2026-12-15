"""Each Shock of Sorrow (59726): did the Maiden (27975) turn from the tank within 7 s, to whom, and what broke that
member's stun first (Storm of Grief 59772 / Pillar of Woe 59727 / other damage) between the shock and the switch."""
import gzip, sys, collections
tot = collections.Counter()
for d in sys.argv[1:]:
    rows = [l.rstrip('\n').split('\t') for l in gzip.open(d + '/events.tsv.gz', 'rt')]
    shocks = sorted({int(r[0]) for r in rows if r[1] == 'damage' and r[4] == '59726'})
    shocks = [t for i, t in enumerate(shocks) if i == 0 or t - shocks[i - 1] > 3000]
    for t in shocks:
        sw = None
        for r in rows:
            tt = int(r[0])
            if t <= tt <= t + 7000 and r[1] == 'state' and r[5] == '27975' and ' t1=' in r[7]:
                who = r[7].split(' t1=')[1].split(':')[0]
                if who != '1141':
                    sw = (tt, who); break
        if not sw:
            tot['stayed'] += 1; continue
        brk = [ (int(r[0]), r[4]) for r in rows if r[1] == 'damage' and r[3] == sw[1] and t < int(r[0]) <= sw[0] and r[4] not in ('59726',) and r[6] != '0']
        cause = {'59772': 'storm', '59727': 'pillar'}.get(brk[0][1], 'other:' + brk[0][1]) if brk else 'none'
        tot[cause] += 1
        print(d, t // 1000, 'switch->', sw[1], f"+{(sw[0]-t)/1000:.1f}s", cause)
print(dict(tot))
