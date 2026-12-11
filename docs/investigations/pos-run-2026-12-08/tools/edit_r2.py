import sys
from pathlib import Path
p = Path(sys.argv[1]); s = p.read_text()
def sub(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
sub("pack 323 619.5 -19.4 513.0 radius=0.0 side=0 elite=1 spawns=202119 # 1xWrathbone Laborer",
    "pack 323 619.5 -19.4 513.0 radius=0.0 side=0 elite=1 spawns=202119 hold=624.6,24.9,514.3 pull=30 from=629.6,9.7,514.5 # 1xWrathbone Laborer (hold: 14.6 yd from the north end of the second drake's patrol; fought 46 yd back at node 283)")
sub("pack 423 679.2 -100.6 513.8 radius=0.0 side=0 elite=1 spawns=201991 # 1xIceborn Proto-Drake\n", "")
sub("node 331 639.7 -20.7 514.5\n",
    "pack 324 634.1 -20.2 513.7 radius=0.0 side=0 elite=1 spawns=201991 hold=624.6,24.9,514.3 pull=26 from=634.6,-5.5,514.3 spotwait=90 # 1xIceborn Proto-Drake (+ Ymirjar Skycaller rider), a patrol (path 2019910) between (679.2,-100.6) and (634.1,-20.2) along the route itself; it walked into the Laborer fight at pack 323 and killed the shaman and the mage (pos_nova r6): pulled alone at its north end from node 315, fought back at node 283\nnode 331 639.7 -20.7 514.5\n")
sub("spawns=201876,201926,201939,202158 cc=0 #",
    "spawns=201876,201926,201939,202158 hold=1058.8,-65.5,634.1 pull=30 from=1061.6,-49.7,634.5 cc=0 #")
sub("(cc=0: the priest's opening", "(hold at node 1425: after a cc=0 pull the tank walked back to 1056,-79 alone and one Warrior went for the shaman, pos_nova r5; cc=0: the priest's opening")
p.write_text(s); print("ok")
