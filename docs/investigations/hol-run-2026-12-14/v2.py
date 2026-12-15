"""Route V2: packs 627 and 655 fought at node 602 (1349.2,-210.0,48.8) with the group held at node 583
(1348.6,-226.0,39.6), 16 yd below in sight (.raidtest los 583->602 true) and out of the 15 yd Steam Blast cone.
Fought at 1355,-201 on the top (V1), melee stood within 19 yd of the patrolling pack 655 and it opened on them in
8 of 72 runs; a rogue looting there was killed (hol-run-2026-12-14 b9 realm 6). Usage: v2.py <route in> <route out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)
sub("hold=1348.5,-221.0,41.7 pull=35 from=1346.0,-206.0,50.3 fight=1355.0,-201.0,52.0 stay=1 clear=126955:20",
    "hold=1348.6,-226.0,39.6 pull=35 from=1346.0,-206.0,50.3 fight=1349.2,-210.0,48.8 stay=1 clear=126955:20")
sub("hold=1348.5,-221.0,41.7 pull=35 from=1349.8,-194.0,52.7 fight=1355.0,-201.0,52.0 stay=1",
    "hold=1348.6,-226.0,39.6 pull=35 from=1349.8,-194.0,52.7 fight=1349.2,-210.0,48.8 stay=1")
note = (" V2 (b9 realm 6): fight= moved down to node 602 and hold= to node 583 - on the top the melee stood within 19 yd of "
        "pack 655's patrol, which opened on them in 8 of 72 runs and killed a rogue left looting there; at 602 they stand "
        "23 yd off it, and 583 sees 602 from 16 yd, beyond the cone.")
sub("beyond the 15 yd of the cone)", "beyond the 15 yd of the cone)" + note)
open(dst, "w").write(s)
