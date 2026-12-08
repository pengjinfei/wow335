# Joust dismounts per run: Ride Vehicle (67830) off before the stage-wide dismount, then trampled (67867 on self),
# remount time, death before remount. Usage: dismount.py <batch dir>...
import gzip, sys, glob, collections
NAMES = {'1176': 'tank', '1177': 'priest', '1178': 'rogue', '1179': 'mage', '1180': 'shaman'}
for d in sys.argv[1:]:
    tot = collections.Counter()
    for rd in sorted(glob.glob(d + '/realm*')):
        ev = []
        for line in gzip.open(rd + '/events.tsv.gz', 'rt'):
            f = line.rstrip('\n').split('\t')
            if len(f) < 8:
                continue
            t = int(f[0])
            if t > 260000:
                break
            if f[1] == 'state' and f[4] == '67830' and f[2] in NAMES:
                ev.append((t, f[2], 'on' if f[7].startswith('aura:on') else 'off'))
            elif f[1] == 'state' and f[4] == '67867' and f[7].startswith('aura:on') and f[2] in NAMES:
                ev.append((t, f[2], 'trampled'))
            elif f[1] == 'death' and f[2] in NAMES:
                ev.append((t, f[2], 'death'))
        offs = [e for e in ev if e[2] == 'off']
        # the stage-wide dismount: every member off in the same sample
        by_t = collections.Counter(t for t, _, k in offs)
        mass = {t for t, c in by_t.items() if c >= 4}
        out = []
        for t, who, k in offs:
            if t in mass:
                continue
            later = [e for e in ev if e[1] == who and e[0] >= t]
            back = next((e[0] for e in later if e[2] == 'on'), None)
            tr = next((e[0] for e in later if e[2] == 'trampled' and e[0] - t <= 2000), None)
            dead = next((e[0] for e in later if e[2] == 'death' and (back is None or e[0] < back)), None)
            out.append(f"{NAMES[who]}@{t//1000}s{' trampled' if tr else ''}"
                       f"{' remount+%ds' % ((back - t)//1000) if back and not dead else ''}{' DIED+%ds' % ((dead - t)//1000) if dead else ''}")
            tot['dismount'] += 1; tot['trampled'] += bool(tr); tot['died'] += bool(dead)
        print(rd.split('/')[-2] + '/' + rd.split('/')[-1], '; '.join(out) or '-')
    print('  TOTAL', dict(tot))
