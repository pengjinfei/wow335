import gzip, sys
for d, t, g in [("b1/realm1",2152,"1074"),("b1/realm5",1801,"1072"),("b4/realm8",2001,"1074"),("b5/realm4",2213,"1072"),("b5/realm3",2136,"1074")]:
    out = []
    for line in gzip.open(d + "/events.tsv.gz", "rt"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8: continue
        tt = int(c[0]) / 1000
        if not (t - 15 <= tt <= t + 0.5): continue
        if c[1] == "damage" and c[3] == g and c[5] in ("28838",): out.append("%.1f hit %s spell %s" % (tt, c[6], c[4]))
        if c[1] == "state" and c[2] == g and c[7].startswith("pos:") and int(c[0]) % 2000 < 1000: out.append("%.1f %s" % (tt, c[7]))
        if c[1] == "state" and c[2] == "1071" and c[7].startswith("pos:") and int(c[0]) % 4000 < 1000: out.append("%.1f tank %s" % (tt, c[7]))
    print("==", d, t, g); print("\n".join(out))
