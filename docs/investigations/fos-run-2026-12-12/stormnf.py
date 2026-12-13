"""J count: Soulstorm (69049) ticks on members outside a fear window (fear on .. off + 1.5 s), per role."""
import gzip, sys, collections
tot = collections.Counter()
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    rows = [r for r in rows if len(r) >= 8]
    tank = next((r[2] for r in rows if r[7].startswith("tank_actions")), None)
    heal = next((r[2] for r in rows if r[7].startswith("heal_actions")), None)
    until = {}; c = collections.Counter()
    for r in rows:
        t = int(r[0])
        if r[4] == "68950" and r[1] == "state" and r[7].startswith("aura:on"):
            until[r[2]] = t + int(r[7].split("left=")[1].split(" ")[0]) + 1500
        if r[1] == "damage" and r[4] == "69049":
            role = "tank" if r[3] == tank else "healer" if r[3] == heal else "dps"
            c[("feared_" if t <= until.get(r[3], 0) else "") + role] += 1
    tot.update(c); tot["runs"] += 1
    if c: print(d[-40:], dict(c))
print("TOTAL", dict(tot))
