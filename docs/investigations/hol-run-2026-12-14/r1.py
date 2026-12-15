import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
old = "pack 1237 1033.0 -115.8 61.3 radius=8.8 side=0 elite=3 spawns=126902,126920,126934 clear=126935:20 # 1xStormforged Runeshaper, 1xStormforged Sentinel, 1xTitanium Vanguard"
assert s.count(old) == 1
new = ("pack 1237 1033.0 -115.8 61.3 radius=8.8 side=0 elite=3 spawns=126902,126920,126934 clear=126935:20 "
       "hold=1062.2,-147.7,61.6 pull=30 from=1062.3,-131.7,61.9 stay=1 "
       "# 1xStormforged Runeshaper, 1xStormforged Sentinel, 1xTitanium Vanguard (hold/from/stay: fought back at the hold of pack 1230. "
       "Fought where it met the group in the corridor, its Vanguard's Charge (58619, a random target every 12-15 s) knocked ranged "
       "standing at x 1062-1071 10-16 yd east, into aggro of pack 1213 and pack 1237 side=1: 13 such knockbacks and 5 east pulls "
       "in 40 runs, the fire mage killed in hol-run-2026-12-14 b5 realm 3. Coming from the north-west to the hold, it knocks them "
       "south-east, away from both)")
open(dst, "w").write(s.replace(old, new))
