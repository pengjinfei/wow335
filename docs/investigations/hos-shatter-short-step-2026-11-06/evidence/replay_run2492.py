"""Replay the fatal first Shatter from the frozen N1 realm1 logs."""
import json
import math
import re
from pathlib import Path

root = Path(__file__).resolve().parent
prefix = root / 'n1-realm1'
events = [line.split('\t', 7) for line in prefix.with_name(prefix.name + '-events.tsv').read_text().splitlines()]
spread = prefix.with_name(prefix.name + '-spread.txt').read_text().splitlines()
mage, shaman = '1144', '1145'


def vector(s):
    return tuple(map(float, s.split(',')))


def tick(line):
    return int(re.search(r'app_ms=(\d+)', line)[1])


fall, = (row for row in events if row[2] == shaman and
         'last_move=(955.86,804.28,191.72) issuer=shatter spread' in row[7])
anchor, = (line for line in spread if 'spline_end=(955.86,804.28,191.72)' in line)
offset = tick(anchor) - int(fall[0]) + int(re.search(r'age_ms=(\d+)', fall[7])[1])
grip, stone, shatter = [min(int(r[0]) for r in events if r[1:3] == ['spell', mage] and r[4] == spell)
                        for spell in ('50833', '50812', '61547')]
slam = grip - 2000
slow_ticks = [int(r[0]) for r in events if r[1:3] == ['spell', mage] and r[4] == '50836'
              and grip < int(r[0]) <= stone]
assert len(slow_ticks) == 5 and slow_ticks[-1] == stone
death, = (r for r in events if r[1:4] == ['death', mage, shaman] and int(r[0]) == shatter)
mage_death_pos, shaman_death_pos = [vector(s) for s in re.findall(r'(?:unit|killer)_pos=([\d.,-]+)', death[7])]

moves = {}
for role, suffix in [('mage', 'dnfive'), ('shaman', 'enfive')]:
    moves[role] = []
    for line in spread:
        at = tick(line) - offset
        if not (slam <= at < stone and re.search(fr'bot=\w+{suffix} ', line) and 'moved=true' in line):
            continue
        origin, endpoint = [vector(s) for s in re.findall(r'(?: pos| spline_end)=\(([\d.,-]+)\)', line)]
        moves[role].append(dict(at_ms=at, remaining_ms=stone-at, start=origin, end=endpoint,
                                chord_yd=math.dist(origin, endpoint),
                                launch_speed=float(re.search(r' speed=([\d.]+)', line)[1]), log=line))
assert len(moves['mage']) == 4
last_mage, last_shaman = moves['mage'][-1], moves['shaman'][-1]
slow = slow_ticks[-2]
for move, stop in [(last_mage, mage_death_pos), (last_shaman, shaman_death_pos)]:
    before_slow_ms = max(slow - move['at_ms'], 0)
    budget = (before_slow_ms * move['launch_speed'] +
              (move['remaining_ms'] - before_slow_ms) * last_shaman['launch_speed']) / 1000
    move.update(ideal_budget_yd=budget, observed_chord_yd=math.dist(move['start'], stop),
                constant_speed_eta_floor_s=move['chord_yd'] / move['launch_speed'],
                unstoned_eta_floor_s=before_slow_ms / 1000 +
                (move['chord_yd'] - before_slow_ms * move['launch_speed'] / 1000) / last_shaman['launch_speed'])
    assert move['observed_chord_yd'] <= budget + 0.03 < move['chord_yd']

def pair_distance(a, b):
    return math.dist(a[:2], b[:2])


snapshots = []
for r in events:
    if r[1:3] != ['state', mage] or not r[7].startswith('pos:') or not slam - 2200 <= int(r[0]) <= shatter:
        continue
    peer, = (p for p in events if p[:3] == [r[0], 'state', shaman] and p[7].startswith('pos:'))
    a, b = vector(r[7][4:]), vector(peer[7][4:])
    snapshots.append(dict(ms=int(r[0]), mage=a, shaman=b, spacing_2d_yd=pair_distance(a, b)))

damage = [r for r in events if r[1] == 'damage' and r[3] == mage and slam <= int(r[0]) <= shatter]
hp = [r for r in events if r[1:3] == ['state', mage] and r[7].startswith('resource:') and slam - 2200 <= int(r[0]) <= shatter]
assert 'hp=788/15593' in hp[-1][7] and damage[-1][2:6] == [shaman, mage, '61547', '0']
assert int(damage[-1][6]) == 7563
print(json.dumps(dict(realm=1, run=2492, offset_ms=offset, clock_anchor=[fall, anchor],
                      estimated_slam_ms=slam, grip_ms=grip, slow_ticks_ms=slow_ticks, stone_ms=stone,
                      shatter_ms=shatter, moves=moves, snapshots=snapshots, mage_hp_samples=hp,
                      mage_damage=damage, death=death,
                      death_spacing_2d_yd=pair_distance(mage_death_pos, shaman_death_pos),
                      mage_end_vs_shaman_death_2d_yd=pair_distance(last_mage['end'], shaman_death_pos),
                      both_scored_endpoints_2d_yd=pair_distance(last_mage['end'], last_shaman['end'])), indent=2))
