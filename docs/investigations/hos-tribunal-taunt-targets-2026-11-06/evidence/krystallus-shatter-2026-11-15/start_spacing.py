"""Per Shatter: spacing at the start of the stone (first slammed spread row per bot) vs at the end, vs worst damage taken."""
import gzip, re, collections, statistics, sys
N = {'Wxiwgdanfive': 'tank', 'Wxiwgdbnfive': 'priest', 'Wxiwgdcnfive': 'rogue', 'Wxiwgddnfive': 'mage', 'Wxiwgdenfive': 'shaman'}
R = {1141: 'tank', 1142: 'priest', 1143: 'rogue', 1144: 'mage', 1145: 'shaman'}
PAT = re.compile(r'app_ms=(\d+) bot=(\S+) pos=\(([-\d.]+),([-\d.]+),[-\d.]+\) boss_dist=([\d.]+) nearest=([\d.-]+) .*?slammed=(\w+) .*?boss_pos=\(([-\d.]+),([-\d.]+),[-\d.]+\) .*?stone_ms=(-?\d+)')
out = []
for d in sys.argv[1:]:
    for n in range(1, 6):
        rows = []
        for l in gzip.open(f'{d}/realm{n}/Playerbots.txt.gz', 'rt'):
            if l.startswith('krystallus-spread app_ms'):
                m = PAT.search(l)
                rows.append(dict(t=int(m[1]), bot=N[m[2]], x=float(m[3]), y=float(m[4]), boss=float(m[5]), near=float(m[6]),
                                 slam=m[7] == 'true', bx=float(m[8]), by=float(m[9]), stone=int(m[10])))
        pc = []
        for t in sorted(r['t'] + r['stone'] for r in rows if r['slam'] and r['stone'] >= 0):
            if pc and t - pc[-1][-1] < 2000: pc[-1].append(t)
            else: pc.append([t])
        pc = [sum(c) / len(c) for c in pc]
        ev = [l.split('\t', 7) for l in gzip.open(f'{d}/realm{n}/events.tsv.gz', 'rt')]
        ec = []
        for x in [(int(r[0]), int(r[2]), int(r[3]), int(r[6])) for r in ev if r[1] == 'damage' and r[4] == '61547']:
            if ec and x[0] - ec[-1][-1][0] < 1500: ec[-1].append(x)
            else: ec.append([x])
        if not ec or not pc: continue
        off = max(((sum(1 for e in ec if any(abs(e[0][0] + o - p) < 800 for p in pc)), o) for o in [p - e[0][0] for p in pc for e in ec]))[1]
        for e in ec:
            t = e[0][0] + off
            recv = collections.Counter(); pair = collections.Counter()
            for _, s, v, dm in e:
                if v in R: recv[R[v]] += dm
                if s in R and v in R: pair[(R[s], R[v])] += dm
            win = [r for r in rows if r['slam'] and t - 9000 <= r['t'] <= t]  # stone lasts ~8 s before Shatter
            first, last = {}, {}
            for r in win:
                first.setdefault(r['bot'], r); last[r['bot']] = r
            if not first: continue
            out.append(dict(run=f'{d[4:16]} r{n}', t=round(t / 1000), worst=max(recv.values()) if recv else 0,
                            worst_who=recv.most_common(1)[0][0] if recv else '', top=pair.most_common(1)[0] if pair else None,
                            start={k: round(v['near'], 1) for k, v in first.items()},
                            end={k: round(v['near'], 1) for k, v in last.items()},
                            boss={k: round(v['boss'], 1) for k, v in first.items()}))
bad = [o for o in out if o['worst'] > 12000]; ok = [o for o in out if o['worst'] <= 12000]
def med(xs): return round(statistics.median(xs), 1) if xs else None
for name, grp in (('bad(>12k)', bad), ('ok', ok)):
    s = [min(o['start'].values()) for o in grp]; e = [min(o['end'].values()) for o in grp]
    per = collections.defaultdict(list)
    for o in grp:
        for k, v in o['start'].items(): per[k].append(v)
    print(f"{name}: n={len(grp)} min-start-nearest median={med(s)} min-end-nearest median={med(e)} "
          f"start<5yd={sum(1 for v in s if v < 5)} per-bot start median={ {k: med(v) for k, v in per.items()} }")
print('worst victim (bad):', collections.Counter(o['worst_who'] for o in bad).most_common())
print('top pair (bad):', collections.Counter(o['top'][0] for o in bad if o['top']).most_common(6))
for o in bad: print(o['run'], o['t'], o['worst_who'], o['worst'], 'start', o['start'], 'end', o['end'])
