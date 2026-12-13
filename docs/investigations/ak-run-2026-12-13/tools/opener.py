"""Per fight (team_stage out_of_combat -> fighting), who the first engaged creature went for (tank, or the member),
and deaths in fights opened on a non-tank. Usage: opener.py <realmdir>..."""
import gzip, sys, collections
NAMES = {}
cnt = collections.Counter(); deaths = collections.Counter(); bad = []
for d in sys.argv[1:]:
    fighting = False; opened = False; who = None; t0 = 0; along = 0
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8: continue
        t = int(p[0])
        if p[7].startswith('route_progress:along='):
            along = int(p[7].split('=')[1].split()[0])
        if p[7].startswith('team_stage:'):
            f = p[7].startswith('team_stage:fighting')
            if f and not fighting: opened = False; who = None; t0 = t
            fighting = f
        elif 'creature_engage:' in p[7] and not opened and p[3] in ('1091','1092','1093','1094','1095'):
            opened = True; who = p[3]; cnt[who] += 1
            if who != '1091': bad.append((d, t // 1000, along, who))
        elif p[1] == 'death' and p[2] in ('1092','1093','1094','1095') and opened and who != '1091' and t - t0 < 60000:
            deaths[who] += 1
print('first victim per fight:', dict(cnt)); print('deaths within 60 s of a non-tank opener, by opener:', dict(deaths))
by = collections.Counter((b[2] // 50 * 50, b[3]) for b in bad)
print('non-tank openers by along bucket/member:', sorted(by.items()))
