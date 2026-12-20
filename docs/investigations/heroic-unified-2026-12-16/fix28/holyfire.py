#!/usr/bin/env python3
"""Trial of the Champion, Argent Confessor Paletress: Holy Fire (67676/66538, 3 s cast, DoT every 2 s) on a non-tank,
and whether the Memory's Waking Nightmare fear (damage ticks 67677/66552) ran on the same target during the DoT.
usage: holyfire.py <data dir> <batch glob> [...] [--list]"""
import glob, gzip, re, sys, collections
D = sys.argv[1]; pats = [a for a in sys.argv[2:] if not a.startswith('--')]; LIST = '--list' in sys.argv
HOLY = {'67676', '66538'}; FEAR = {'67677', '66552'}
c = collections.Counter()
for pat in pats:
    for f in sorted(glob.glob(f'{D}/{pat}/realm*/events.tsv.gz')):
        casts = []; fear = collections.defaultdict(list); hp = collections.defaultdict(list); dead = {}; tank = None; seen = False
        try:
            for line in gzip.open(f, 'rt', errors='replace'):
                p = line.rstrip('\n').split('\t')
                if len(p) < 8: continue
                t = int(p[0])
                if p[7].startswith('tank_state:'): tank = p[2]
                if p[1] == 'spell' and p[4] in HOLY: casts.append((t, p[3])); seen = True
                elif p[1] == 'damage' and p[4] in FEAR: fear[p[3]].append(t)
                elif seen and p[7].startswith('resource:'):
                    m = re.search(r'hp=(\d+)/(\d+).*alive=(\w+)', p[7])
                    if m:
                        hp[p[2]].append((t, int(m.group(1)) / int(m.group(2))))
                        if m.group(3) == 'false' and p[2] not in dead: dead[p[2]] = t
        except (OSError, EOFError): continue
        if not seen: continue
        lane = f[len(D) + 1:-len('/events.tsv.gz')]; c['runs'] += 1
        for t, v in casts:
            if v == tank: c['on the tank'] += 1; continue
            c['on a non-tank'] += 1
            feared = any(t <= x <= t + 12000 for x in fear[v])
            low = min([h for x, h in hp[v] if t <= x <= t + 12000] or [1])
            died = v in dead and t <= dead[v] <= t + 12000
            c['feared under it'] += feared; c['under 30%'] += low < 0.3; c['died'] += died
            if LIST and (feared or low < 0.3): print(f'{lane} t={t/1000:.0f} target={v} feared={feared} lowest={low*100:.0f}% died={died}')
print(' '.join(f'{k}={v}' for k, v in c.items()))
