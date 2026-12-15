"""Route V6: pack 1180 pulled by the tank alone, the group held at node 1168. Usage: v6.py <route> <out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
a = "spawns=126911,126928,126929 # 1xStormforged Runeshaper, 1xStormforged Sentinel, 1xStormforged Tactician"
assert s.count(a) == 1
s = s.replace(a, "spawns=126911,126928,126929 hold=1063.1,-183.7,56.7 pull=30 # 1xStormforged Runeshaper, 1xStormforged "
              "Sentinel, 1xStormforged Tactician; V6 (hol-run-2026-12-14 b15 realm 6): the leader walked at it to 23 yd and "
              "stopped for a drinking mage; the rogue following went on past it into the Sentinel's aggro and died "
              "under all three (opened on a non-tank first in 5 of 88 runs, b5-b15). The group now waits at node 1168.")
open(dst, "w").write(s)
