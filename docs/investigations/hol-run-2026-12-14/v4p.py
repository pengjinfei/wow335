"""Route V4' (on V4+V5): pack 655's group hold from node 602 down to 583, out of Steam Blast range of the fight at
the top. Usage: v4p.py <route> <out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
a = "spawns=126954,126955 hold=1349.2,-210.0,48.8 pull=35"
assert s.count(a) == 1
s = s.replace(a, "spawns=126954,126955 hold=1348.6,-226.0,39.6 pull=35")
b = "outside the Steam Blast cone of a mob in front of the leader)."
assert s.count(b) == 1
s = s.replace(b, b + " V4' (b14): held at 602, 10.7 yd off the fight, the group took 54 Steam Blasts from the "
              "patrol in 8 runs (9-18 a batch before V4, priest and mage too): the hold is 583, 25.8 yd off (.raidtest "
              "los 583->T true), where the group already stands for 627.")
open(dst, "w").write(s)
