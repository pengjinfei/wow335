"""Check the historical preparation position against native path probe output."""
import gzip
import json
from math import dist
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = HERE.parent / 'recall-self-full-2026-11-10'

def read(name):
    return json.loads((HERE / name).read_text())

origin = (988.68, 797.81, 198.71)
boss = (1004.24, 769.85)
boss_distance = dist(origin[:2], boss)
with gzip.open(FULL / 'n1-realm1-events.tsv.gz', 'rt') as stream:
    sample = {}
    for line in stream:
        ms, _, guid, _, _, _, _, detail = line.rstrip('\n').split('\t', 7)
        if ms == '752257' and detail.startswith('pos:'):
            sample[int(guid)] = tuple(map(float, detail[4:].split(',')))
        if int(ms) > 752257:
            break
assert len(sample) == 5 and sample[1145] == origin
current = [sample[guid][:2] for guid in (1141, 1142, 1143, 1144)]
# Only the priest's logged preparation spline is material to this nearest-peer check.
projected = [current[0], (989.64, 789.93), *current[2:]]
def score(point, peers):
    return min(dist(point[:2], peer) for peer in peers)

def accepted(path, points, step, radius):
    if 'type=0x01' not in path or len(points) < 2:
        return False
    return (all(origin[2] - 1 <= p[2] <= origin[2] + 2 for p in points)
            and dist(points[-1][:2], origin[:2]) <= step + .01
            and dist(points[-1][:2], boss) <= radius
            and score(points[-1], current) > score(origin, current)
            and min(score(points[-1], current), score(points[-1], projected))
            > min(score(origin, current), score(origin, projected)))

standard = [r for r in read('pre-knockback-standard-paths.json') if 'path_points' in r]
assert not any(accepted(r['path_line'], r['path_points'], r['step'], 35) for r in standard)
tiny = [r for r in read('pre-knockback-short-paths.json') if r['step'] == 1.25 and 'points' in r]
accepted_tiny = [r for r in tiny if dist(r['xy'], boss) <= boss_distance
                 and accepted(r['path'], r['points'], r['step'], boss_distance)]
best = max(accepted_tiny, key=lambda r: min(score(r['points'][-1], current), score(r['points'][-1], projected)))
assert best['angle'] == 0 and best['points'][-1] == [989.32, 797.55, 198.98]
assert .64 <= score(best['points'][-1], current) - score(origin, current) <= .66

post = [r for r in read('post-knockback-geometry.json') if r['role'] == 'shaman' and 'points' in r]
assert len(post) == 33 and all(any(p[2] < 194.83 for p in r['points']) for r in post)
assert all(abs(min(p[2] for p in r['points']) - 194.39) < .001 for r in post)
print(f"PASS: standard steps have no improvement; preparation {score(origin, current):.2f} -> "
      f"{score(best['points'][-1], current):.2f} yd; all 33 probed post-knockback paths cross 194.39")
