"""Joins fos-wail-beam ticks (Server.txt.gz) with the beam hits (events): per tick, who was hit and their angle/dist
off the beam line; prints hits with lateral distance (dist*sin) to check the band width."""
import gzip, sys, math, re
for d in sys.argv[1:]:
    ticks = [l for l in gzip.open(d + "/Server.txt.gz", "rt", errors="replace") if "fos-wail-beam" in l]
    hits = [l.split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt") if "\t70324\t" in l or "\t68873\t" in l]
    hits = [(int(h[0]), h[3]) for h in hits if h[1] == "damage"]
    # group hits into ticks: a new tick starts when > 250 ms after the previous hit
    groups = []
    for t, who in hits:
        if groups and t - groups[-1][0] < 250: groups[-1][1].add(who)
        else: groups.append([t, {who}])
    # episodes: ticks numbered 1..29 in the log; hit groups per episode are split by gaps > 5 s
    eps_t, cur = [], []
    for l in ticks:
        n = int(re.search(r"tick=(\d+)", l).group(1))
        if n == 1 and cur: eps_t.append(cur); cur = []
        cur.append(l)
    if cur: eps_t.append(cur)
    eps_h, cur = [], []
    for g in groups:
        if cur and g[0] - cur[-1][0] > 5000: eps_h.append(cur); cur = []
        cur.append(g)
    if cur: eps_h.append(cur)
    for et, eh in zip(eps_t, eps_h):
        t0 = eh[0][0]
        for g in eh:
            k = round((g[0] - t0) / 500)  # tick index from first hit (first hit assumed tick 1)
            if k >= len(et): continue
            pl = dict((m.group(1), (float(m.group(2)), float(m.group(3)))) for m in re.finditer(r" (\d+):(-?[\d.]+)/([\d.]+)", et[k]))
            for who in g[1]:
                if who in pl:
                    a, r = pl[who]
                    print(d[-6:], f"tick{k+1} hit {who} rel={a:+.1f} dist={r:.1f} lateral={r*math.sin(math.radians(a)):+.1f}")
            for who, (a, r) in pl.items():
                if who not in g[1] and abs(a) < 90 and abs(r * math.sin(math.radians(a))) < 9:
                    print(d[-6:], f"tick{k+1} MISS {who} rel={a:+.1f} dist={r:.1f} lateral={r*math.sin(math.radians(a)):+.1f}")
