"""Oculus, Mage-Lord Urom: Frostbomb (51103) damage the group takes after the fight has ended, and the lowest member then.
usage: urom_after.py <data dir> [batch glob ...] [--list]"""
import collections, glob, gzip, re, sys
D = sys.argv[1]; pats = [a for a in sys.argv[2:] if not a.startswith('--')] or ['*']; LIST = '--list' in sys.argv
c = collections.Counter(); rows = []
for pat in pats:
    for f in sorted(glob.glob(f'{D}/{pat}/realm*/events.tsv.gz')):
        try:
            if 'heroic-oc' not in open(f[:-len('events.tsv.gz')] + 'terminal.json').read(): continue
        except OSError: continue
        dmg = []; stage = []; hp = collections.defaultdict(list)
        try:
            for line in gzip.open(f, 'rt', errors='replace'):
                p = line.rstrip('\n').split('\t')
                if len(p) < 8: continue
                t = int(p[0])
                if p[1] == 'damage' and p[4] == '51103': dmg.append((t, p[3], int(p[6] or 0)))
                elif p[7].startswith('team_stage:'): stage.append((t, p[7].split()[0][11:]))
                elif p[7].startswith('resource:hp='):
                    m = re.match(r'resource:hp=(\d+)/(\d+)', p[7])
                    if m and int(m[2]): hp[p[2]].append((t, int(m[1]) / int(m[2])))
        except (OSError, EOFError): continue
        if not dmg: continue
        last = dmg[-1][0]
        end = next((t for t, s in stage if s == 'out_of_combat' and t > dmg[0][0]), None)   # first out of combat after the first bomb
        if end is None: continue
        after = [d for d in dmg if d[0] > end]
        low = min((x for v in hp.values() for t, x in v if end < t <= end + 40000), default=1.0)
        dead = sum(1 for v in hp.values() if any(x == 0 for t, x in v if end < t <= end + 40000))
        lane = f[len(D) + 1:-len('/events.tsv.gz')]
        c['runs'] += 1; c['runs_hit_after'] += bool(after); c['damage_after'] += sum(d[2] for d in after)
        c['lowest_under_50'] += low < 0.5; c['lowest_under_30'] += low < 0.3; c['died_after'] += dead
        rows.append((sum(d[2] for d in after), lane, len(after), (last - end) / 1000, low))
if LIST:
    for d, lane, n, secs, low in sorted(rows, reverse=True)[:15]: print(f'{lane} damage_after={d} ticks={n} last_tick=+{secs:.0f}s lowest={low*100:.0f}%')
print(' '.join(f'{k}={v}' for k, v in c.items()))
