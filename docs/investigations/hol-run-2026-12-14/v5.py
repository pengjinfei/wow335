"""Route V5 (on top of V4): fight packs 1143 at the 1160 hold, and 1205/1221 at node 1168, off the two Titanium
Vanguard patrols. Usage: v5.py <route with V4> <out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
NOTE1143 = (" V5 (hol-run-2026-12-14 b14 realms 5 and 7): fought where it stands, 7-11 yd from the pull spot of 1160, the "
            "group then drank there, inside the aggro of the 1160 Vanguard patrol's south end; both Vanguards opened "
            "with Poison Tipped Spear on a member, dead in 1 s. Pulled from 1072,-232 back to the 1160 hold (.raidtest "
            "los from->both Constructs true, hold->from true), the fight and the rest are 48 yd off the patrol.")
NOTE1205 = (" V5 (hol-run-2026-12-14 b14 realm 8): fought at the pull spot, the tank then went 27 yd south and the "
            "priest left there was charged and fled north into 1221 and the 1230 patrol (1230 joined 3 of 48 runs). "
            "Pulled from 1062,-168 to node 1168 (.raidtest los from->Vanguard true, hold->from true).")
NOTE1221 = (" V5: pulled from 1058,-155 back to node 1168 like 1205 (.raidtest los from->Sentinel true, hold->from "
            "true), away from the 1230 patrol's pull spot.")
EDITS = [
    ("spawns=126893 # 1xStormforged Construct", "spawns=126893 hold=1072.0,-245.0,61.2 pull=30 from=1072.0,-232.0,61.2 # 1xStormforged Construct;" + NOTE1143),
    ("spawns=126894 # 1xStormforged Construct", "spawns=126894 hold=1072.0,-245.0,61.2 pull=30 from=1072.0,-232.0,61.2 # 1xStormforged Construct;" + NOTE1143),
    ("spawns=126913,126944 # 1xStormforged Runeshaper, 1xTitanium Vanguard", "spawns=126913,126944 hold=1063.1,-183.7,56.7 pull=30 from=1062.0,-168.0,56.6 # 1xStormforged Runeshaper, 1xTitanium Vanguard;" + NOTE1205),
    ("spawns=126932 # 1xStormforged Sentinel", "spawns=126932 hold=1063.1,-183.7,56.7 pull=30 from=1058.0,-155.0,60.3 # 1xStormforged Sentinel;" + NOTE1221),
]
for a, b in EDITS:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(dst, "w").write(s)
