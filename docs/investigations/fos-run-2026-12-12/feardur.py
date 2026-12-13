import gzip, sys, math
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    rows = [r for r in rows if len(r) >= 8]
    on = {}; out = []
    tremor = [(int(r[0]), r[7]) for r in rows if r[1] == "spell" and r[4] == "8143"]
    boss = None
    for r in rows:
        if r[5] == "36497" and r[7].startswith("unit:pos="):
            boss = tuple(map(float, r[7][9:].split(" ")[0].split(",")[:2]))
        if r[4] == "68950" and r[1] == "state":
            t = int(r[0])
            if r[7].startswith("aura:on"):
                left = int(r[7].split("left=")[1].split(" ")[0]); on[r[2]] = t - (3000 - left)
            elif r[2] in on:
                out.append((t - on.pop(r[2])) / 1000)
    tt = []
    for t, x in tremor:
        if "dst=" in x and boss:
            p = tuple(map(float, x.split("dst=")[1].split(",")[:2])); tt.append(round(math.dist(p, boss), 1))
    print(d[-30:], "fear on->off (s, sampled 1 s):", out, "tremor dist from Bronjahm:", tt)
