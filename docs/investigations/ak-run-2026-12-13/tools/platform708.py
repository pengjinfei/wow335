"""Packs 708/712 (Eyes of Taldaram + Frostbringers on the platforms): where the tank fought them (z 10 s after the
first engage: platform >= 15, below < 15), the tank's distance to the nearest of them when it began, Dark Counterspell
hits on members, and member deaths within 60 s. Usage: platform708.py <realmdir>..."""
import gzip, sys, re, math
PACKS = {'708': {'131909', '131910', '131917', '131918'}, '712': {'131907', '131908', '131915', '131916'}}
for d in sys.argv[1:]:
    ev = [l.rstrip('\n').split('\t') for l in gzip.open(f'{d}/events.tsv.gz', 'rt')]
    for name, spawns in PACKS.items():
        t0 = None; first = None; guids = set()
        for p in ev:
            if len(p) < 8: continue
            if 'creature_engage' in p[7]:
                m = re.search(r'spawn_id=(\d+)', p[7])
                if m and m.group(1) in spawns:
                    guids.add(p[2])
                    if t0 is None:
                        t0 = int(p[0]); first = p[7].split('victim_dist=')[1].split()[0]
        if t0 is None: print(f'{d}\t{name}\tnot engaged'); continue
        z = None; cs = 0; deaths = []
        for p in ev:
            if len(p) < 8: continue
            t = int(p[0])
            if z is None and p[2] == '1091' and p[7].startswith('pos:') and t >= t0 + 10000:
                z = float(p[7][4:].split(',')[2])
            if t0 <= t <= t0 + 60000:
                if p[1] == 'damage' and p[4] == '59111' and p[2] in guids: cs += 1
                if p[1] == 'death' and p[2] in ('1091', '1092', '1093', '1094', '1095'): deaths.append(p[2])
        print(f'{d}\t{name}\tfought={"platform" if z is not None and z >= 15 else "below"}\tz={z}\tengage_dist={first}\tcounterspell={cs}\tdeaths={",".join(deaths) or "-"}')
