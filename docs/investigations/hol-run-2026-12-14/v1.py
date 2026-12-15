"""Route V1: Steam Blast (59141: 15 yd, 53-degree cone from each Blistering Steamrager at its target, knocks back) -
the tank fights where the group, waiting at the hold, is out of the cone and has it in sight (.raidtest los two-pass,
hol-run-2026-12-14 ramplos*.py). Usage: v1.py <route in> <route out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
def sub(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
note579 = (" (fight= V1: Steam Blast (59141) is a 15 yd 53-degree cone from each Steamrager at the tank; with stay=1 and no "
           "fight= the tank came back to the hold where the group stood: 57-74 Steam Blast hits on non-tanks a batch here, "
           "15-35 before stay=1, and a mage dead (hol-run-2026-12-14 b6 realm 7). Fought at node 567, the top of the first leg, "
           "in sight of the hold 18 yd below: the pack comes from the east, its cone and knockback point west, the group north)")
sub("hold=1340.7,-212.4,30.0 pull=30 from=1332.0,-229.0,37.8 stay=1 # 2xBlistering Steamrager, 1xUnbound Firestorm;",
    "hold=1340.7,-212.4,30.0 pull=30 from=1332.0,-229.0,37.8 fight=1340.8,-228.4,38.7 stay=1 # 2xBlistering Steamrager, 1xUnbound Firestorm" + note579 + ";")
note627 = (" (fight= V1: the tank fought wherever the pack met it on the top, partly out of sight of the hold 11 yd lower "
           "(.raidtest los hold->node 619 false); the priest walked up onto it and two Steam Blasts killed it, "
           "hol-run-2026-12-14 b6 realm 7; 28-73 Steam Blast hits on non-tanks a batch. Fought at 1355,-201 on the top, in "
           "sight of the hold 23 yd below, beyond the 15 yd of the cone)")
sub("hold=1348.5,-221.0,41.7 pull=35 from=1346.0,-206.0,50.3 stay=1 clear=126955:20 # 1xBlistering Steamrager, 2xUnbound Firestorm; HAND EDIT (hol-run-2026-12-12)",
    "hold=1348.5,-221.0,41.7 pull=35 from=1346.0,-206.0,50.3 fight=1355.0,-201.0,52.0 stay=1 clear=126955:20 # 1xBlistering Steamrager, 2xUnbound Firestorm; HAND EDIT (hol-run-2026-12-12)" + note627)
sub("hold=1348.5,-221.0,41.7 pull=35 from=1349.8,-194.0,52.7 stay=1 # HAND EDIT hold/stay (hol-run-2026-12-12);",
    "hold=1348.5,-221.0,41.7 pull=35 from=1349.8,-194.0,52.7 fight=1355.0,-201.0,52.0 stay=1 # HAND EDIT hold/stay (hol-run-2026-12-12); fight= V1 as pack 627;")
open(dst, "w").write(s)
