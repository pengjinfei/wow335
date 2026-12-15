"""Timeline around a death: route progress, creature_engage, Vanguard spells/damage on non-tanks, member positions.
usage: vg.py <realmdir> <t_from_s> <t_to_s>"""
import gzip, sys
d, a, b = sys.argv[1], int(sys.argv[2]) * 1000, int(sys.argv[3]) * 1000
for line in gzip.open(d + "/events.tsv.gz", "rt"):
    c = line.rstrip("\n").split("\t")
    if len(c) < 8 or not a <= int(c[0]) <= b:
        continue
    x = c[7]
    if (x.startswith("route_progress") or "creature_engage" in x or c[1] == "death"
            or (c[1] in ("spell", "damage") and c[5] == "28838" and c[4] != "0")
            or (x.startswith("pos:") and int(c[0]) % 2000 < 600)):
        print(c[0], c[1], c[2], c[3], c[4], c[5], c[6], x[:150])
