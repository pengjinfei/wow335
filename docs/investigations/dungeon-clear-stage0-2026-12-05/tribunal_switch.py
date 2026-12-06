"""Tribunal slow pickups with the tank still on an earlier pull: per tank_state sample in the window, is the tank's
victim hitting the tank (melee on the tank in the last 2.5 s: TankAssistTrigger's "has aggro" proxy), did it die in the
window, and whom were the new wave's creatures hitting. Run from the repo root: tribunal_switch.py <batch dir>..."""
import bisect
import collections
import gzip
import sys
from pathlib import Path

sys.path.insert(0, 'docs/investigations/dungeon-clear-stage0-2026-12-05')
sys.path.insert(0, 'tools/runlab')
import oracles  # noqa: E402
import tribunal_pickup  # noqa: E402

AGGRO_MS = 2500
c = collections.Counter()
first_hit = collections.Counter()
for b in sys.argv[1:]:
    for ev in sorted(Path(b).glob('realm*/events.tsv.gz')):
        rows = [l.rstrip('\n').split('\t', 7) for l in gzip.open(ev, 'rt')]
        o = oracles.scan(ev)
        tank = o['tank']
        mage = {g for g, s in oracles.specs(ev.parent).items() if s.startswith('mage')}
        on_tank = collections.defaultdict(list)   # creature -> melee times on the tank
        hits = collections.defaultdict(list)      # creature -> (t, victim) melee
        last_seen = {}
        for r in rows:
            if r[1] == 'damage':
                if r[3] == tank and r[4] == '0':
                    on_tank[r[2]].append(int(r[0]))
                if r[4] == '0':
                    hits[r[2]].append((int(r[0]), r[3]))
                last_seen[r[2]] = int(r[0])
                last_seen[r[3]] = int(r[0])
        states = [(int(r[0]), r[3]) for r in rows if r[1] == 'state' and r[2] == tank and r[7].startswith('tank_state:')]
        owner = {e: i for i, p in enumerate(o['pulls']) for e in p['enemies']}
        for w in tribunal_pickup.waves(ev):
            if w['cause'] != 'still on an earlier pull':
                continue
            p = next(p for p in o['pulls'] if p['t'] == w['t0'])
            i = o['pulls'].index(p)
            end = p['tank_first']
            old = [v for t, v in states if p['t'] <= t <= end and v != '0' and owner.get(v, i) < i]
            if not old:
                continue
            v = old[0]
            times = on_tank.get(v, [])
            k = bisect.bisect_right(times, p['t'])
            aggro = k and p['t'] - times[k - 1] <= AGGRO_MS
            died = last_seen.get(v, 0) <= end + 1000
            c[('old victim hitting the tank' if aggro else 'old victim not on the tank',
               'killed it in the window' if died else 'still alive')] += 1
            new_first = sorted((t, vic) for e in p['enemies'] for t, vic in hits.get(e, []) if t >= p['t'])
            if new_first:
                vic = new_first[0][1]
                first_hit['tank' if vic == tank else 'mage' if vic in mage else 'other member'] += 1
print('| old victim at contact | in the window | waves |\n|---|---|---:|')
for (a, d), n in sorted(c.items()):
    print(f'| {a} | {d} | {n} |')
print('\nnew wave first melee on:', dict(first_hit))
