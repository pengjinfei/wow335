# Joust: for each mount lost (rider's Ride Vehicle 67830 off outside the stage-wide dismount), the 30 s before it:
# Defend stacks (66482 aura rows, caster = mount), hostiles holding the mount as t1 and their distance, new target picks
# (t1 switching to the mount at 10000 threat = the Charge pick). Baseline over all mounted rider-seconds.
# Usage: mount.py <batch dir>...
import gzip, sys, glob, collections, math
NAMES = {'1176': 'tank', '1177': 'priest', '1178': 'rogue', '1179': 'mage', '1180': 'shaman'}
base = collections.Counter(); lost = collections.Counter()
for d in sys.argv[1:]:
    for rd in sorted(glob.glob(d + '/realm*')):
        mount = {}; stacks = {}; pos = {}; ride = {}; lastup = {}
        units = {}            # guid -> (t1guid, threat, pos)
        seq = []              # per-second snapshots
        offs = []; deaths = {}
        picks = collections.defaultdict(list)  # mount guid -> pick times
        lastt1 = {}
        cur_t = None
        def snap(t):
            for p in NAMES:
                if not ride.get(p): continue
                m = mount.get(p)
                if m is None: continue
                on = [u for u, (t1, th, up) in units.items() if t1 == m]
                near = [u for u in on if p in pos and math.dist(units[u][2], pos[p]) <= 6.0]
                seq.append((t, p, m, stacks.get(m, 0), len(on), len(near), stacks.get(m, 0) < 3 and t - lastup.get(m, 0) > 4500, stacks.get(m,0) <= 1 and t - lastup.get(m, 0) > 4500))
        for line in gzip.open(rd + '/events.tsv.gz', 'rt'):
            f = line.rstrip('\n').split('\t')
            if len(f) < 8: continue
            t = int(f[0])
            if t > 200000: break
            sec = t // 1000
            if cur_t is not None and sec != cur_t:
                snap(cur_t * 1000)
            cur_t = sec
            if f[1] == 'death' and f[2] in NAMES: deaths.setdefault(f[2], t)
            if f[1] != 'state': continue
            x = f[7]
            if f[4] == '66482' and f[2] in NAMES:
                if x.startswith('aura:on') and f[3] != '0':
                    if int(f[6]) > stacks.get(f[3], 0): lastup[f[3]] = t
                    mount[f[2]] = f[3]; stacks[f[3]] = int(f[6])
                elif mount.get(f[2]):
                    stacks[mount[f[2]]] = 0
            elif f[4] == '67830' and f[2] in NAMES:
                on = x.startswith('aura:on'); ride[f[2]] = on
                if not on: offs.append((t, f[2]))
            elif x.startswith('pos:') and f[2] in NAMES:
                pos[f[2]] = tuple(map(float, x[4:].split(',')[:2]))
            elif x.startswith('unit:') and f[5] not in ('36558', '0'):
                kv = dict(a.split('=', 1) for a in x[5:].split() if '=' in a)
                if kv.get('alive') != 'true' or kv.get('hostile') != 'true' or 't1' not in kv:
                    units.pop(f[2], None); continue
                g, th = kv['t1'].split(':')
                up = tuple(map(float, kv['pos'].split(',')[:2]))
                if lastt1.get(f[2]) != g and th == '10000': picks[g].append(t)
                lastt1[f[2]] = g
                units[f[2]] = (g, int(th), up)
        mass = {t for t, _ in offs if sum(abs(t - u) <= 3000 for u, _ in offs) >= 4}
        first_mass = min(mass) if mass else 10**9
        for t, p, m, st, on, near, r_idle, r_idle1 in seq:
            if t < first_mass:
                base['s'] += 1; base['st%d' % st] += 1; base['on'] += on; base['near'] += near; base['focus2'] += on >= 2; base['idle'] += r_idle; base['idle1'] += r_idle1
        for t0, p in offs:
            if t0 in mass or t0 > first_mass: continue
            m = mount.get(p)
            w = [r for r in seq if r[1] == p and t0 - 30000 <= r[0] < t0]
            pk = [x for x in picks.get(m, []) if t0 - 30000 <= x < t0]
            dead = deaths.get(p)
            lost['n'] += 1
            for r in w:
                lost['s'] += 1; lost['st%d' % r[3]] += 1; lost['on'] += r[4]; lost['near'] += r[5]; lost['focus2'] += r[4] >= 2; lost['idle'] += r[6]; lost['idle1'] += r[7]
            lost['picks'] += len(pk)
            print(f"{rd.split('/')[-2]}/{rd.split('/')[-1]} {NAMES[p]} lost mount {m} @{t0/1000:.0f}s"
                  f"{' DIED +%.1fs' % ((dead - t0)/1000) if dead and dead > t0 and dead - t0 < 20000 else ''}"
                  f" charge-picks/30s={len(pk)}")
            print('   t-sec stacks/targeting/within6:', ' '.join(f"{(r[0]-t0)//1000}:{r[3]}/{r[4]}/{r[5]}" for r in w[-20:]))
def show(n, c):
    s = c['s'] or 1
    print(n, 'rider-s', c['s'], 'stacks0-3 %', [round(100 * c['st%d' % k] / s) for k in range(4)],
          'mean hostiles on mount %.2f' % (c['on'] / s), 'within 6yd %.2f' % (c['near'] / s), '>=2 on it %d%%' % (100 * c['focus2'] / s), 'Defend ready but <3 stacks %d%%' % (100*c['idle']/s), '<=1 stack and ready %d%%' % (100*c['idle1']/s))
show('ALL mounted (before stage dismount)', base)
show('30 s before a lost mount', lost)
print('charge picks per lost mount in last 30 s: %.1f' % (lost['picks'] / max(lost['n'], 1)))
