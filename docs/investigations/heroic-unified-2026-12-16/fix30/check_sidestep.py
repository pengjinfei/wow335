"""Recheck the lateral step against the two-pass terrain measurements and observed pull geometry."""
from math import dist, hypot
from pathlib import Path
import re


def check():
    pairs = (Path(__file__).parent / 'iron-los.txt').read_text().splitlines()
    assert len(pairs) == 29 and pairs[-1] == 'shutdown 0 []'
    probes = {}
    for row in pairs[1:-1:2]:
        m = re.search(r'from=\(([^)]+)\).* los=(true|false) ', row)
        assert m
        probes[tuple(map(float, m[1].split(',')[:2]))] = m[2] == 'true'

    tank, iron, hold = (124.72, 72.54), (103.615, 59.1528), (122.7, 90.8)
    dx, dy = (x - y for x, y in zip(iron, tank))
    span = hypot(dx, dy)
    assert 24.99 < span < 25.01
    assert not probes[124.7, 72.5] and not probes[121.3, 70.4]
    sides = [(tank[0] - side * dy / span, tank[1] + side * dx / span) for side in (4, -4)]
    for point, visible in zip(sides, (True, False)):
        measured = min(probes, key=lambda sample: dist(point, sample))
        assert dist(measured, point) < .15 and probes[measured] == visible
        assert dist(point, hold) < 50 and dist(point, iron) < 28
        for neighbor in ((109.54, 45.5503), (103.125, 46.6215)):
            assert dist(point, neighbor) > 22.5
    print('Two lateral candidates checked against recorded static LOS')


if __name__ == '__main__':
    check()
