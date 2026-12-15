"""Route: revert V4' (pack 655 hold back from 583 to node 602). Usage: v4r.py <route> <out>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
a = "spawns=126954,126955 hold=1348.6,-226.0,39.6 pull=35"
assert s.count(a) == 1
s = s.replace(a, "spawns=126954,126955 hold=1349.2,-210.0,48.8 pull=35")
b = "where the group already stands for 627."
assert s.count(b) == 1
s = s.replace(b, b + " Reverted (b18, independent read of b14-b18): the fight with 627 ends about 5 yd from 602, so "
              "the group is held again at once; held at 583 the leader first walked 22 yd down to it, the members "
              "looted or followed up onto the top meanwhile and the returning patrol opened on one of them, 6 runs in "
              "b15-b18, a priest dead (0 in b14 with 602). Steam Blast on non-tanks did not drop with 583 either.")
open(dst, "w").write(s)
