"""Count exposure to three or more melee Warriors over both ambush waves."""
import gzip
import math
import sys
from pathlib import Path


def facing(run):
    pos, live, victims = {}, {}, {}
    tank = target = yaw = start = None
    waves = {}
    with gzip.open(run / 'events.tsv.gz', 'rt') as log:
        for line in log:
            ms, kind, src, dst, spell, entry, value, detail = line.split('\t', 7)
            ms = int(ms)
            if detail.startswith('tank_state:'):
                tank, target = src, dst
                yaw = float(detail.split(' orientation=')[1]) if ' orientation=' in detail else None
            if entry in ('36841', '36842') and detail.startswith('creature_engage:') and 'spawn_id=0 ' in detail:
                y = float(detail.split(' pos=')[1].split(',')[1])
                wave = 'lower' if 10 < y < 30 else 'upper'
                start, warriors, casters, counts = waves.setdefault(wave, (ms, set(), set(), [0] * 6))
                (warriors if entry == '36841' else casters).add(src)
            if start is None or ms - start >= 40000:
                continue
            if kind == 'damage' and dst != tank and src in casters and spell == '70277':
                counts[3] += int(value)
            if kind == 'spell' and src == tank and spell == '66235':
                counts[4] += 1
            if not detail.startswith(('pos:', 'unit:pos=')):
                continue
            pos[src] = tuple(map(float, detail.split()[0].split(':')[-1].split('=')[-1].split(',')))
            if 'alive=true' in detail:
                live[src], victims[src] = ms, dst
            elif 'alive=false' in detail:
                live.pop(src, None)
            if src != tank or yaw is None:
                continue
            x, y, _ = pos[tank]
            close = [g for g in warriors if ms - live.get(g, 0) < 1500 and victims[g] == tank
                     and math.dist(pos[g], pos[tank]) <= 5]
            if len(close) < 3:
                continue
            held = target in casters and ms - live.get(target, 0) < 1500 and victims[target] == tank
            behind = sum((pos[g][0]-x)*math.cos(yaw)+(pos[g][1]-y)*math.sin(yaw) < 0 for g in close) >= 3
            counts[0] += behind
            counts[1] += held and math.dist(pos[target], pos[tank]) <= 5
            counts[2] += held and behind
            if held and math.dist(pos[target], pos[tank]) <= 5:
                dx, dy = pos[target][0]-x, pos[target][1]-y
                counts[5] += sum((pos[g][0]-x)*dx + (pos[g][1]-y)*dy < 0 for g in close) >= 3
    for _, warriors, casters, counts in waves.values():
        assert len(warriors) == 4 and len(casters) == 2 and counts[0] >= counts[2], run
    return waves


if __name__ == '__main__':
    print('run  wave  behind  held_near  held_behind  non_tank_bolts  saves  opposite_near')
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob('realm*/events.tsv.gz')):
            for label, data in facing(path.parent).items():
                print(path.parent, label, *data[-1])
