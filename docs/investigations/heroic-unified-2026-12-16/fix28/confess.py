#!/usr/bin/env python3
"""Trial of the Champion, Paletress: when she summons the Memory the whole party is stunned 5 s (66547). How low
was the lowest member when the stun landed, and did anyone die before 3 s after it ended?
usage: confess.py <data dir> [batch glob ...] [--list]"""
import collections, glob, gzip, re, sys
D = sys.argv[1]; pats = [a for a in sys.argv[2:] if not a.startswith('--')] or ['*']; LIST = '--list' in sys.argv
c = collections.Counter()
for pat in pats:
    for f in sorted(glob.glob(f'{D}/{pat}/realm*/events.tsv.gz')):
        hp = {}; t0 = None; low = None; died = set()
        try:
            for line in gzip.open(f, 'rt', errors='replace'):
                p = line.rstrip('\n').split('\t')
                if len(p) < 8: continue
                t = int(p[0])
                if t0 and t > t0 + 8000: break
                if p[7].startswith('resource:hp='):
                    m = re.match(r'resource:hp=(\d+)/(\d+)', p[7]); pct = 100 * int(m[1]) / max(1, int(m[2]))
                    if t0 is None: hp[p[2]] = pct
                    elif pct == 0: died.add(p[2])
                elif t0 is None and p[4] == '66547' and 'aura:on' in p[7]:
                    t0 = t; low = min(hp.items(), key=lambda kv: kv[1]) if hp else None
        except (OSError, EOFError): continue
        if t0 is None or low is None: continue
        lane = f[len(D) + 1:-len('/events.tsv.gz')]
        c['runs'] += 1; c['lowest_under_70'] += low[1] < 70; c['lowest_under_50'] += low[1] < 50; c['lowest_under_30'] += low[1] < 30; c['with_a_death'] += bool(died)
        if LIST and (low[1] < 70 or died): print(f'{lane} t={t0/1000:.0f} lowest={low[0]} {low[1]:.0f}% died={sorted(died)}')
print(' '.join(f'{k}={v}' for k, v in c.items()))
