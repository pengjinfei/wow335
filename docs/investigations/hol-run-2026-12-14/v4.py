"""Route V4 (replaces V3): pack 655 back after 627; the leader waits for the patrol on the top at 1355,-201 (where
the 627 fight leaves the melee) while the group waits 10.7 yd below at node 602, in sight and off the patrol path.
Usage: v4.py <route with V3> <out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
lines = open(src).read().split("\n")
v3 = [i for i, l in enumerate(lines) if l.startswith("pack 624 1332.8 -160.7 52.1")]
assert len(v3) == 1
del lines[v3[0]]
node635 = [i for i, l in enumerate(lines) if l.startswith("node 635 ")]
assert len(node635) == 1
new = ("pack 655 1332.8 -160.7 52.1 radius=21.6 side=0 elite=2 spawns=126954,126955 hold=1349.2,-210.0,48.8 pull=35 "
       "from=1355.0,-201.0,52.0 spotwait=90 stay=1 # 2xBlistering Steamrager, one patrolling (waypoint_data 1269540, "
       "126955 follows at 3 yd). V4 (hol-run-2026-12-14 b9 realm 6, b10 realm 8): the patrol comes back over the ramp "
       "top 26-36 s after 627 is pulled, as that fight (13-49 s) ends; with the leader gone down to the hold it opened on "
       "a member left looting up there, 9 of 80 runs, two dead. Now the leader waits for it on the top at 1355,-201, "
       "where 627's fight leaves the melee, and the group 10.7 yd below at node 602 (.raidtest los 602->T true; 26 yd "
       "off the patrol path; outside the Steam Blast cone of a mob in front of the leader). Pulling it first is not "
       "possible: the only way onto the top passes 13.5 yd from 627's Firestorm 126964 (V3, b12: 627 first in 6 of 8).")
lines.insert(node635[0] + 1, new)
open(dst, "w").write("\n".join(lines))
