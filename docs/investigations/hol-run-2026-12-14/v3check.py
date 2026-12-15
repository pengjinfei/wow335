"""V3 check per run: when pack 655 (126954/126955) and pack 627 (126953/126963/126964) were first engaged, by whom,
the patrol's distance to 627's centre at its engage, and whether both were in one fight (627 within 15 s of 655).
usage: v3check.py <batch>..."""
import gzip, glob, re, sys, math
P627 = (1366.6, -183.4)
tot = dict(runs=0, nontank=0, chain=0, order_ok=0)
for b in sys.argv[1:]:
    for d in sorted(glob.glob(b + "/realm*")):
        tank, e = None, {}
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if c[1] != "state":
                continue
            x = c[7]
            if tank is None and x.startswith("tank_state:"):
                tank = c[2]
            elif "creature_engage:" in x:
                m = re.search(r"spawn_id=(\d+)", x)
                if not m:
                    continue
                key = "655" if m[1] in ("126954", "126955") else "627" if m[1] in ("126953", "126963", "126964") else None
                if key and key not in e:
                    p = re.search(r" pos=([0-9.-]+),([0-9.-]+)", x)
                    e[key] = (int(c[0]) / 1000, c[3] == tank, math.dist((float(p[1]), float(p[2])), P627))
        tot["runs"] += 1
        a, k = e.get("655"), e.get("627")
        nontank = bool(a and not a[1])
        chain = bool(a and k and abs(a[0] - k[0]) < 15)
        tot["nontank"] += nontank
        tot["chain"] += chain
        tot["order_ok"] += bool(a and k and a[0] < k[0])
        fmt = lambda v: f"t={v[0]:.0f} {'tank' if v[1] else 'NON-TANK'} {v[2]:.0f}yd-from-627" if v else "-"
        print(f"{d}\t655 {fmt(a)}\t627 {fmt(k)}\tchain={chain}")
print("TOTAL", tot)
