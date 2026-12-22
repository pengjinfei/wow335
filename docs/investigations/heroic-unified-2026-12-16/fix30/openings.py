"""Compare entry into combat from a quiet party to the first contact with Gundrak pack 699."""
from pathlib import Path
import gzip
import json
import math
import re
import sys
from collections import defaultdict

PACK = {127052, 127053, 127057, 127063}


def point(s):
    return tuple(map(float, s.split()[0].split(',')))


def inspect(lane, key, pack=PACK):
    players = {}
    for r in sorted(lane.glob('rosters/*-slot-*.tsv')):
        fields = dict(x.split('\t', 1) for x in r.read_text().splitlines() if '\t' in x)
        players[int(fields['guid'].split()[-1])] = fields['spec'].split('_')[0]
    tank, = [g for g, role in players.items() if role == 'paladin']
    assert len(players) == 5
    last, prev, contacts, hits = {}, {}, [], defaultdict(list)
    quiet = previous = -10000
    threat = {}
    injury, hp = defaultdict(list), defaultdict(list)
    with gzip.open(lane/'events.tsv.gz', 'rt') as events:
        for line in events:
            ms, kind, a, b, sid, entry, value, x = line.split('\t', 7)
            t = int(ms)
            if kind == 'damage' and int(b) in players and int(a) not in players and int(value) > 0:
                injury[int(b)].append((t, int(value)))
            if x.startswith('resource:hp='):
                current, full = map(int, x.split('=')[1].split()[0].split('/'))
                if full:
                    hp[int(a)].append((t, 100*current/full))
            if x.startswith('team_stage:'):
                quiet = t if x.startswith('team_stage:out_of_combat ') else -10000
            elif x.startswith('unit:') and 't1=' in x:
                threat.setdefault(int(a), (t, x.split('t1=')[1].split()[0]))
            elif x.startswith('pos:'):
                u = int(a)
                prev[u] = last.get(u)
                last[u] = t, point(x[4:])
            elif x.startswith('creature_engage:'):
                u, v = int(a), int(b)
                spawn = re.search(r'spawn_id=(\d+)', x)
                cold = t - quiet <= 1250 and t - previous > 4000
                previous = t
                if (not spawn or not int(spawn[1]) or v not in players or 'victim_member=true' not in x
                        or not (last.get(v) and last.get(tank))):
                    continue
                loc = point(x.split(' pos=')[1])
                age = max(t - last[v][0], t - last[tank][0])
                td, vd = [math.dist(loc, last[g][1]) for g in (tank, v)]
                step = math.dist(prev[v][1], loc) - vd if prev.get(v) else 0
                real = float(x.split("victim_dist=")[1].split()[0])
                near = float(x.split("nearest_member=")[1].split()[0])
                def moved(g):
                    if not prev.get(g) or last[g][0] - prev[g][0] > 1250:
                        return '-'
                    return round(math.dist(prev[g][1], last[g][1]), 2)
                contacts.append((t, u, v, int(spawn[1]), cold, age, td, vd, step, real, near,
                                 moved(tank), moved(v)))
            elif kind in ('spell', 'damage') and int(a) in players and int(b) > 0:
                hits[int(b)].append((t, int(a), sid, kind))
    patrol = next((t for t, _, _, sp, *_ in contacts if sp == 127069), None)
    first = True
    for t, mob, victim, spawn, cold, age, td, vd, step, real, near, tank_move, victim_move in contacts:
        focus = key == 'gd' and spawn in pack and first
        if focus:
            first = False
        if not (cold or focus):
            continue
        related = [h for h in hits[mob] if -1500 <= h[0]-t <= 100]
        attacks = [h for h in hits[mob] if 0 <= h[0]-t <= 10000 and h[3] == 'damage']
        tank_hit = next((h[0]-t for h in attacks if h[1] == tank), '-')
        other_hit = next((h[0]-t for h in attacks if h[1] != tank), '-')
        damage = sum(v for h, v in injury[victim] if t <= h <= t+3000)
        lowest = min((v for h, v in hp[victim] if t <= h <= t+5000), default=None)
        print(lane.parent.name, lane.name, key, t, spawn, players[victim], int(cold), age,
              round(td, 2), round(vd, 2), round(step, 2), related[0][2] if related else '-',
              tank_hit, other_hit, int(focus), patrol-t if focus and patrol is not None else '-', real, near,
              threat[mob][1].split(':')[-1] if mob in threat and 0 <= threat[mob][0]-t < 1250 else '-',
              damage, round(lowest, 1) if lowest is not None else '-', tank_move, victim_move)


if __name__ == '__main__':
    root = Path(sys.argv[1])
    packs = {'377': {127019}, '394': {127045, 127058}, '418': {127013, 127023, 127024},
             '699': PACK, '1030': {127201, 127202, 127203}}
    group = sys.argv.pop(2).split('=')[1] if sys.argv[2].startswith('--group=') else '699'
    print(f'batch lane key ms spawn first quiet age tankDist victimDist closing spell tankHit partyHit pack{group} patrolDelta victimDistNow nearestNow threat1 damage3 hp5 tankStep victimStep')
    for batch in sys.argv[2:]:
        for p in sorted((root/batch).glob('realm*/terminal.json')):
            assert p.parent.joinpath('events.tsv.gz').exists(), p
            inspect(p.parent, json.loads(p.read_text())['scenario'].split('-')[1], packs[group])
