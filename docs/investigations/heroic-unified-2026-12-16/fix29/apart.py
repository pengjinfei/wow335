#!/usr/bin/env python3
"""A fight that starts on a non-tank with the tank far away: how often, where, how it ends.

For every creature_engage on a party member that opens a fight (no engage in the 10 s before), the distance from the
victim to the leader (the source of the route_progress rows, the tank) at that moment. Listed when it is 35 yd or more:
lane, dungeon, second, victim, distances, the victim's lowest health in the next 15 s, whether it died.
usage: apart.py <data dir> <batch glob>... [--list]
"""
import glob, gzip, json, os, re, sys, math, collections
args = [a for a in sys.argv[1:] if a != '--list']
root, globs = args[0], args[1:]
FAR = 35.0
tot = collections.Counter(); runs = collections.Counter(); rows = []
for g in globs:
    for lane in sorted(glob.glob(os.path.join(root, g, 'realm*'))):
        try:
            dungeon = re.search(r'heroic-([a-z]+)', json.load(open(lane + '/terminal.json'))['scenario']).group(1)
        except Exception:
            continue
        runs[dungeon] += 1
        pos, tank, last, pending = {}, None, -1e9, []
        for line in gzip.open(lane + '/events.tsv.gz', 'rt', errors='replace'):
            f = line.rstrip('\n').split('\t')
            if len(f) < 8:
                continue
            t, src, x = int(f[0]) / 1000, f[2], f[7]
            if x.startswith('pos:'):
                pos[src] = tuple(map(float, x[4:].split(',')[:3]))
            elif x.startswith('route_progress'):
                tank = src
            elif x.startswith('resource:hp='):
                hp, mx = map(int, x[12:].split(' ')[0].split('/'))
                for p in pending:
                    if p['victim'] == src and t <= p['t'] + 15:
                        p['low'] = min(p['low'], 100 * hp // max(mx, 1)); p['died'] |= hp == 0
            elif x.startswith('creature_engage') and 'victim_member=true' in x:
                opens, last = t - last > 10, t
                victim = f[3]
                if opens and tank and victim != tank and victim in pos and tank in pos:
                    d = math.dist(pos[victim], pos[tank])
                    if d >= FAR:
                        vd = re.search(r'victim_dist=([\d.]+)', x).group(1)
                        sp = re.search(r'spawn_id=(\d+)', x)
                        p = dict(lane=os.path.relpath(lane, root), dungeon=dungeon, t=t, victim=victim, tank=round(d),
                                 vd=vd, spawn=sp.group(1) if sp else '?', low=100, died=False)
                        pending.append(p); rows.append(p)
for p in rows:
    k = p['dungeon']; tot[k, 'n'] += 1; tot[k, 'low'] += p['low'] < 50; tot[k, 'died'] += p['died']
    if '--list' in sys.argv:
        print(f"{p['lane']} {p['dungeon']} t={p['t']:.0f} victim={p['victim']} tank_away={p['tank']} mob_dist={p['vd']} "
              f"spawn={p['spawn']} lowest={p['low']}% died={p['died']}")
for d in sorted(runs):
    print(f"{d}: runs={runs[d]} opened_on_non_tank_with_tank_35yd_away={tot[d,'n']} under_50={tot[d,'low']} "
          f"died={tot[d,'died']}")
print(f"all: runs={sum(runs.values())} events={len(rows)} under_50={sum(p['low']<50 for p in rows)} "
      f"died={sum(p['died'] for p in rows)}")
