#!/usr/bin/env python3
"""Gundrak, Slad'ran: Poison Nova (59842, a poison of ~2.4k a second for 10 s, 15 yd) on non-tanks.
Per nova: how many non-tanks it hit, how long the poison stayed on each (damage ticks), deaths under it.
usage: poisonnova.py <data dir> <batch glob> [...] [--list]"""
import collections, glob, gzip, sys
D = sys.argv[1]; pats = [a for a in sys.argv[2:] if not a.startswith('--')]; LIST = '--list' in sys.argv
c = collections.Counter()
for pat in pats:
    for f in sorted(glob.glob(f'{D}/{pat}/realm*/events.tsv.gz')):
        ticks = collections.defaultdict(list); dead = {}; tank = None
        try: c['gundrak_runs'] += 'heroic-gd' in open(f[:-len('events.tsv.gz')] + 'terminal.json').read()
        except OSError: pass
        try:
            for line in gzip.open(f, 'rt', errors='replace'):
                p = line.rstrip('\n').split('\t')
                if len(p) < 8: continue
                if p[7].startswith('tank_state:'): tank = p[2]
                elif p[1] == 'damage' and p[4] == '59842': ticks[p[3]].append(int(p[0]))
                elif p[7].startswith('resource:hp=0/') and 'alive=false' in p[7]: dead.setdefault(p[2], int(p[0]))
        except (OSError, EOFError): continue
        if not ticks: continue
        lane = f[len(D) + 1:-len('/events.tsv.gz')]; c['runs'] += 1
        novas = collections.defaultdict(list)           # nova (3 s buckets) -> [(victim, first tick, last tick)]
        for v, ts in ticks.items():
            start = prev = ts[0]
            for x in ts[1:] + [None]:
                if x is None or x - prev > 2500:
                    novas[round(start / 3000)].append((v, start, prev)); start = x
                prev = x
        for hits in novas.values():
            nt = [h for h in hits if h[0] != tank]
            c['novas'] += 1; c['novas_on_non_tank'] += bool(nt)
            for v, a, b in nt:
                died = v in dead and a <= dead[v] <= b + 3000
                c['non_tank_hits'] += 1; c['poison_4s_or_more'] += b - a >= 4000; c['died'] += died
                if LIST: print(f'{lane} t={a/1000:.0f} victim={v} poison={(b-a)/1000:.0f}s with={len(nt)} died={died}')
print(' '.join(f'{k}={v}' for k, v in c.items()))
