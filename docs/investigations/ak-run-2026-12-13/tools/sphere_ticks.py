"""Ticks where 'taldaram flame sphere' fired, and which action executed (OK) on them, per realm dir.
Usage: sphere_ticks.py <realmdir>...  -> per dir: fired ticks, won by avoid, won by others (top)."""
import gzip, sys, re, collections
tick = re.compile(r'^(\S+) --- AI Tick ---')
for d in sys.argv[1:]:
    cur = {}  # bot -> [fired, winner]
    fired = won = 0; others = collections.Counter()
    def close(bot):
        global fired, won
        st = cur.pop(bot, None)
        if st and st[0]:
            fired += 1
            if st[1] == 'avoid flame sphere': won += 1
            else: others[st[1]] += 1
    try:
        f = gzip.open(f'{d}/Playerbots.txt.gz', 'rt', errors='replace')
        for line in f:
            m = tick.match(line)
            if m:
                close(m.group(1)); cur[m.group(1)] = [False, None]; continue
            p = line.split(' ', 1)
            if len(p) < 2 or p[0] not in cur: continue
            rest = p[1]
            if rest.startswith('T:taldaram flame sphere'): cur[p[0]][0] = True
            elif rest.startswith('A:') and rest.rstrip().endswith('- OK') and cur[p[0]][1] is None:
                cur[p[0]][1] = rest[2:].rsplit(' - ', 1)[0]
    except (OSError, EOFError) as e:
        print(d, 'ERR', e); continue
    for b in list(cur): close(b)
    print(f'{d}\tfired={fired}\tavoid={won}\tother={fired-won}\t' + ', '.join(f'{k}:{v}' for k, v in others.most_common(6)))
