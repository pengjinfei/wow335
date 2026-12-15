"""Route V7: (a) the 579 hold / node 549 moved 1.7 yd west onto the ramp; (b) pack 655 gets fight= at node 619.
Usage: v7.py <route> <out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
rep("node 549 1340.7 -212.4 30.0", "node 549 1339.0 -212.4 29.5")
rep("spawns=126945,126946,126958 hold=1340.7,-212.4,30.0 pull=30",
    "spawns=126945,126946,126958 hold=1339.0,-212.4,29.5 pull=30")
rep("# 2xBlistering Steamrager, 1xUnbound Firestorm (fight= V1:",
    "# 2xBlistering Steamrager, 1xUnbound Firestorm (V7 hol-run-2026-12-14 b18-b19: hold 1340.7 sat 0.1 yd off the east "
    "edge of the ramp's navmesh; the regenerated 602 mesh has terrain under the ramp, so a member sent to the exact point "
    "was snapped to z 20.1 below it, out of sight, follow failing: b18 2 runs, b19 realm 2 the priest there while the tank "
    "died unhealed. Moved 1.7 yd west onto the ramp.) (fight= V1:")
rep("spawns=126954,126955 hold=1349.2,-210.0,48.8 pull=35 from=1355.0,-201.0,52.0 spotwait=90 stay=1",
    "spawns=126954,126955 hold=1349.2,-210.0,48.8 pull=35 from=1355.0,-201.0,52.0 fight=1349.8,-194.0,52.7 spotwait=90 stay=1")
rep("# 2xBlistering Steamrager, one patrolling (waypoint_data 1269540, 126955 follows at 3 yd).",
    "# 2xBlistering Steamrager, one patrolling (waypoint_data 1269540, 126955 follows at 3 yd). V7 fight= (b16-b19): "
    "with no fight= the tank brought the patrol back to the hold and fought it in the group, the Steam Blast cone "
    "(15 yd) through the tank hit 31-42 times a batch on non-tanks; now fought at node 619, 16 yd north of the group, "
    "the same spacing as 627's fight.")
open(dst, "w").write(s)
