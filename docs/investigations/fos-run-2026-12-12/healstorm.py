import gzip, sys
tot = [0, 0]
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    rows = [r for r in rows if len(r) >= 8]
    heal = next((r[2] for r in rows if r[7].startswith("heal_actions")), None)
    feared_until = 0; n = 0; nf = 0
    for r in rows:
        t = int(r[0])
        if r[4] == "68950" and r[1] == "state" and r[2] == heal and r[7].startswith("aura:on"):
            feared_until = t + int(r[7].split("left=")[1].split(" ")[0]) + 1500  # +1.5 s to walk back
        if r[1] == "damage" and r[4] == "69049" and r[3] == heal:
            if t <= feared_until: nf += 1
            else: n += 1
    tot[0] += n; tot[1] += nf
    if n or nf: print(d[-45:], "healer storm ticks not feared", n, "after fear", nf)
print("TOTAL not_feared", tot[0], "after_fear", tot[1], "runs", len(sys.argv) - 1)
