"""Static checks of the three recorded situations. Live movement and engine selection require game logs."""
from math import cos, dist, pi, sin
from pathlib import Path

# Probe order: three tank spots, two eye heights, normal then heroic model.
rays = [line.split(' los=')[1].split()[0] for line in Path(__file__).with_name('an-los-round52.txt')
        .read_text().splitlines() if line.startswith('los map=601 ')]
assert rays[1::2] == ['true', 'true', 'false', 'false', 'false', 'false']
assert rays[::2] == ['true'] * 6

# wfull523/realm1, 233.768 s. The rogue's target and the three tormentors.
pack = [(-341.82, -631.91, 2.62), (-343.56, -630.92, 1.67),
        (-342.21, -631.57, 2.69), (-342.39, -631.86, 2.46)]


def fronts(point):
    return sum((point[0]-x)*cos(o) + (point[1]-y)*sin(o) >= 0 for x, y, o in pack)


assert fronts((-344.33, -630.16)) == 4
x, y, o = pack[0]
sides = [(x + 3*cos(o+a*pi), y + 3*sin(o+a*pi)) for a in (.6, -.6, 1, .8, -.8)]
assert min(map(fronts, sides)) == 0
assert fronts((-344.33, -630.16)) > min(map(fronts, sides))

# The healer waits only for an active, healthy return to the same place.
camp = (1735., 638.4, 129.2)
tank = (1707.14, 655.29, 129.59)


def wait(active=True, health=26926/28894, end=camp, healer=camp):
    return (active and health >= .85 and dist(camp, healer) <= 5 and dist(camp, end) <= 5
            and dist(camp, tank) > 5 and dist(healer, end) < dist(healer, tank))


assert wait()
assert not any((wait(active=False), wait(health=.5), wait(end=tank), wait(healer=tank),
                wait(end=(camp[0], camp[1], camp[2]+8))))
print('heroic sight, four fronts and returning pull checked')
