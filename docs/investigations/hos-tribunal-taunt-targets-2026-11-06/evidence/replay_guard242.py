"""Reconstruct guard 242's timeline and generate read-only VMAP probes."""
import hashlib
import json
import math
from pathlib import Path
import struct

from analyze_targets import read_rows

here = Path(__file__).resolve().parent
root = here.parents[3]
rows = read_rows(here / 'p1-realm7-events.tsv')
TANK, GUARD = 831, 242
probe_times = [
    (446287, 835), (449944, 833), (451944, 835), (455104, 834),
    (457112, 834), (461324, 834), (465608, 835), (465703, 835)
]

def dbc(name, ids, select, types):
    data = (root / 'data/world/dbc' / name).read_bytes()
    _, count, columns, size, _ = struct.unpack_from('<4s4I', data)
    row_format = types(columns)
    result = {r[0]: select(r) for r in struct.iter_unpack(row_format, data[20:20+count*size]) if r[0] in ids}
    assert set(result) == ids
    return dict(sha256=hashlib.sha256(data).hexdigest(), rows=result)

spells = dbc('Spell.dbc', {31789, 62124}, lambda r: dict(recovery_ms=r[29], category_ms=r[30], range_index=r[46]),
             lambda n: f'<{n}I')
ranges = dbc('SpellRange.dbc', {4, 5}, lambda r: list(r[1:5]), lambda n: f'<I4f{n-5}I')
spawns = [r for r in rows if r['source']==GUARD and r['detail'].startswith('tribunal_add_spawn:')]
spawn, = spawns
tank_death, = (r for r in rows if r['source']==TANK and r['kind']=='death')
selected, = (r for r in rows if r['source']==TANK and r['target']==GUARD and 'victim=242 melee=true select=242' in r['detail'])
assert tank_death['ms']-selected['ms']==29
casts = [r for r in rows if r['source']==TANK and r['kind']=='spell' and r['spell'] in (31789,62124)]
assert not any(r['source']==TANK and r['target']==GUARD and r['kind']=='spell' and r['spell'] in (31790,62124)
               for r in rows)
assert not any(r['source']==TANK and r['target']==GUARD and r['kind']=='damage' for r in rows)
positions = [r for r in rows if r['kind']=='state' and r['detail'].startswith('pos:')]
frames = []
commands = {}
for t, player in probe_times:
    preceding = [max((r for r in positions if r['source']==id_ and r['ms']<=t), key=lambda r:r['ms'])
                 for id_ in (TANK, player)]
    following = [min((r for r in positions if r['source']==id_ and r['ms']>t), key=lambda r:r['ms'])
                 for id_ in (TANK, player)]
    samples = []
    for pair in (preceding, following):
        points = [tuple(map(float,r['detail'][4:].split(','))) for r in pair]
        cmd = 'raidtest los 599 ' + ' '.join(f'{v:.2f}' for point in points for v in point)
        commands.setdefault(cmd, f'los_{len(commands)+1}')
        samples.append(dict(samples=pair, center_distance_3d=round(math.dist(*points),2),
                            vmap_probe=commands[cmd]))
    cooldown = {}
    for spell, data in spells['rows'].items():
        cast = max((r for r in casts if r['spell']==spell and r['ms']<=t), key=lambda r:r['ms'])
        cooldown[spell] = dict(last_cast=cast, nominal_remaining_ms=max(0,cast['ms']+data['recovery_ms']-t))
    frames.append(dict(event_ms=t, teammate=player, positions=samples, nominal_cooldowns=cooldown))

print(json.dumps(dict(guard=GUARD, spawn=spawn, selected=selected, tank_death=tank_death, spells=spells,
                      ranges=ranges, samples=frames, probes={id_:cmd for cmd,id_ in commands.items()},
                      late_tank_actions=[r for r in rows if r['source']==TANK and
                                         spawn['ms']<=r['ms']<=tank_death['ms'] and r['detail'].startswith('tank_')],
                      guard_events=[r for r in rows if r['source']==GUARD or
                                    r['kind']=='death' and r['target']==GUARD]), indent=2))
