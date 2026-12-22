"""Synthetic collision results for the Ingvar melee landing rule, including hcure49/realm2."""
from math import atan2, cos, dist, pi, remainder, sin

boss = (262.28, -319.11, 180.44)
rogue = (263.77, -317.03, 180.44)
orientation = 1.23


def eligible(point, turn=0, locked=False, axe=None):
    angle = atan2(point[1]-boss[1],point[0]-boss[0])
    half = pi/6 if locked and abs(turn)>=90 else pi/2
    return (abs(point[2]-rogue[2])<=4 and dist(boss[:2],point[:2])>=3 and dist(boss,point)<=5
            and abs(remainder(angle-orientation,2*pi))>half
            and (axe is None or dist(axe[:2],point[:2])>5))


def candidate(degrees, radius=3.5):
    angle = orientation+pi+degrees*pi/180
    return boss[0]+radius*cos(angle), boss[1]+radius*sin(angle), boss[2]


assert not eligible(rogue)
assert not eligible(candidate(0,2))
assert not eligible(candidate(0,2.95))
assert not eligible(candidate(0,5.1))
assert not eligible((*candidate(0)[:2],185))
assert eligible(candidate(0))
assert eligible(candidate(-30),-30)
assert not eligible(candidate(-30),-30,axe=candidate(0))
assert not eligible(candidate(-120),-120)
assert eligible(candidate(-120),-120,True)
assert not eligible(candidate(-120),-60,True)
assert not eligible(candidate(-160),-120,True)
print('Melee landing geometry checked')
