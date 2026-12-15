"""Route V3: the patrolling pack 655 is pulled before pack 627, at the west end of its loop. Usage: v3.py <in> <out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
old = "pack 655 1332.8 -160.7 52.1 radius=21.6 side=0 elite=2 spawns=126954,126955 hold=1348.6,-226.0,39.6 pull=35 from=1349.8,-194.0,52.7 fight=1349.2,-210.0,48.8 stay=1"
new = "pack 624 1332.8 -160.7 52.1 radius=21.6 side=0 elite=2 spawns=126954,126955 hold=1348.6,-226.0,39.6 pull=12 from=1330.0,-178.0,52.3 fight=1349.2,-210.0,48.8 spotwait=90 stay=1"
assert s.count(old) == 1
i = s.index(old)
j = s.index("\n", i)
line = s[i:j].replace(old, new) + (
    " V3 (b9 realm 6, b10 realm 8): pulled first, before pack 627 (along 624, was 655), from the west of its loop"
    " (waypoint_data 1269540): the patrol came back over the ramp top 26-36 s after 627 was pulled, as 627's fight"
    " (13-49 s) ended and a member was left looting up there, and opened on it in 9 of 80 runs, two dead. From"
    " (1330,-178), inside the loop and 33 yd from pack 787, at 12 yd it comes in reach on the leg to waypoint 3, 48 yd from 627 (waypoint 4 is 12.6 yd off).")
s = s[:i] + s[j + 1:]                      # drop the old line
k = s.index("pack 627 1366.6 -183.4 52.1")  # put it before pack 627
s = s[:k] + line + "\n" + s[k:]
open(dst, "w").write(s)
