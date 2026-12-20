#!/usr/bin/env python3
"""Gundrak's keystone crossing: is the party together when the leader sets out, and when the rhino on it engages?

Per Gundrak run: at the moment the leader is first 8 yd along the walkway (start 1742,748,118.8, going +x), the
farthest living member from the start; and 8 s after the rhino's (spawn 127207) first engage, how many living members
are still on the near bank (x < 1760) and how far the farthest one is from the tank. usage: crossgap.py <data dir> <batch glob>... [--list]
"""
import glob, gzip, json, os, sys, math
args = [a for a in sys.argv[1:] if a != '--list']
root, globs = args[0], args[1:]
START = (1742.0, 748.0)
rows = []
for g in globs:
    for lane in sorted(glob.glob(os.path.join(root, g, 'realm*'))):
        try:
            if 'heroic-gd' not in json.load(open(lane + '/terminal.json'))['scenario']:
                continue
        except Exception:
            continue
        pos, alive, tank, at_start, gap, near, died, far = {}, {}, None, False, None, None, 0, 0
        t_engage = None
        for line in gzip.open(lane + '/events.tsv.gz', 'rt', errors='replace'):
            f = line.rstrip('\n').split('\t')
            if len(f) < 8:
                continue
            t, src, x = int(f[0]) / 1000, f[2], f[7]
            if t_engage and near is None and t >= t_engage + 8:
                near = sum(1 for m in pos if alive.get(m, True) and pos[m][0] < 1760)
                far = max(math.dist(pos[m], pos[tank]) for m in pos if alive.get(m, True))
            if x.startswith('pos:'):
                pos[src] = tuple(map(float, x[4:].split(',')[:3]))
                if src == tank and gap is None:
                    p = pos[src]
                    if math.dist(p[:2], START) <= 5 and abs(p[2] - 118.8) < 3:
                        at_start = True
                    elif at_start and p[0] >= 1750 and abs(p[1] - 747) < 6 and abs(p[2] - 119) < 3:
                        gap = max([math.dist(pos[m][:2], START) for m in pos if m != tank and alive.get(m, True)] or [0])
            elif x.startswith('route_progress'):
                tank = src
            elif x.startswith('resource:hp='):
                alive[src] = 'alive=true' in x
                if t_engage and t <= t_engage + 30 and 'alive=false' in x and src in pos:
                    died |= 1
            elif x.startswith('creature_engage') and 'spawn_id=127207 ' in x and t_engage is None:
                t_engage = t
        if gap is not None:
            rows.append((os.path.relpath(lane, root), gap, near, died, far))
for r in rows:
    if '--list' in sys.argv:
        print(f"{r[0]} farthest_at_set_out={r[1]:.0f} on_near_bank_8s_after_engage={r[2]} farthest_from_tank={r[4]:.0f} "
              f"died_within_30s={r[3]}")
n = len(rows)
print(f"gundrak_crossings={n} set_out_with_someone_8yd_behind={sum(r[1] > 8 for r in rows)} "
      f"someone_on_near_bank_8s_after_engage={sum((r[2] or 0) > 0 for r in rows)} "
      f"someone_35yd_from_tank={sum(r[4] >= 35 for r in rows)} died_within_30s={sum(r[3] for r in rows)}")
