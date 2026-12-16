"""Recheck the two stationary ranged deaths from b1/3 against the surveyed side exits."""
from ast import literal_eval
from math import copysign, cos, dist, sin
from pathlib import Path

survey = (Path(__file__).parent/'los-c.txt').read_text().splitlines()
points = literal_eval(survey[0])
bx, by, facing = 550.69, 257.65, 3.22
dx, dy = -sin(facing), cos(facing)
for name in ('mage','shaman'):
    x, y, z = points[name]
    along = (x-bx)*dx + (y-by)*dy
    step = copysign(max(abs(along), 5), along)
    landing = bx+step*dx, by+step*dy
    sample = points[name+'Side']
    assert dist(landing,sample[:2]) < .2 and abs(sample[2]-z)<3
    assert any(row.startswith(name+' '+name+'Side ') and 'los=true' in row for row in survey)
    assert landing[0]>=536 and dist(landing,(553,250))<=22
    assert abs((landing[0]-bx)*cos(facing)+(landing[1]-by)*sin(facing))<1e-5
    seconds = dist((x,y),landing)/7
    assert seconds < 2.5
    print(name, tuple(round(v,2) for v in landing), round(seconds,2), 's at 7 yd/s')
