"""First 50 seconds, h5g group. One sample per second while the rogue is near a live Coldwraith."""
import gzip
import math
import sys
from pathlib import Path


def circle(run):
    waves = {}
    pos, live = {}, {}
    start = None
    with gzip.open(run / 'events.tsv.gz', 'rt') as log:
        for line in log:
            ms, kind, src, dst, spell, entry, value, detail = line.split('\t', 7)
            ms = int(ms)
            if entry == '36842' and detail.startswith('creature_engage:') and 'spawn_id=0 ' in detail:
                wave = 'lower' if float(detail.split(' pos=')[1].split(',')[1]) > 0 else 'upper'
                start, casters, counts = waves.setdefault(wave, (ms, set(), [0] * 6))
                casters.add(src)
            if start is None or ms - start >= 50000:
                continue
            if kind == 'damage':
                if dst == '1133' and src in casters and spell == '0':
                    counts[3] += int(value)
                if dst == '1132' and spell == '34779':
                    counts[4] += int(value)
            if src in casters and detail.startswith('unit:pos='):
                live[src] = ms if 'alive=true' in detail else 0
                pos[src] = tuple(map(float, detail.split()[0].split('=')[1].split(',')))
            if not detail.startswith('pos:'):
                continue
            pos[src] = tuple(map(float, detail[4:].split(',')))
            if src != '1133' or '1132' not in pos:
                continue
            current = [g for g in casters if ms - live.get(g, 0) < 1500]
            if not current:
                continue
            counts[5] += math.dist(pos['1132'], pos['1131']) > 38.5
            counts[2] += any(math.dist(pos['1132'], pos[g]) > 38.5 for g in current)
            if any(math.dist(pos[src], pos[g]) <= 5 for g in current):
                counts[0] += 1
                counts[1] += math.dist(pos['1132'], pos[src]) > 40
    for _, casters, counts in waves.values():
        assert len(casters) == 2 and counts[0] >= counts[1], run
    return waves


if __name__ == '__main__':
    print('run  wave  near  rogue_far  caster_far  rogue_melee  priest_burst  tank_far')
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob('realm*/events.tsv.gz')):
            for label, (_, _, counts) in circle(path.parent).items():
                print(path.parent, label, *counts)
