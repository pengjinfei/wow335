"""Hall of Watchers: Titanium waves (2-4 woken together, 5 s later they attack the player who stepped on the
areatrigger). Per run: waves, waves whose victim is not the tank, fears (19134) on non-tanks there.
Usage: watchers.py <batch>..."""
import gzip, sys, glob
TIT = {"28961", "28965"}
tot = {"runs": 0, "waves": 0, "nontank_waves": 0, "runs_nontank": 0, "fears": 0}
for a in sys.argv[1:]:
    for d in sorted(glob.glob(a + "/realm*")):
        try: f = gzip.open(d + "/events.tsv.gz", "rt")
        except FileNotFoundError: continue
        tank = None; waves = {}; fears = 0; fear_t = {}; incombat = {}
        for line in f:
            c = line.rstrip("\n").split("\t")
            if len(c) < 8: continue
            if c[1] == "state" and tank is None and c[7].startswith("tank_state:"): tank = c[2]
            if c[1] == "state" and c[5] in TIT and c[7].startswith("creature_engage:"):
                t = int(c[0]) // 1000
                k = next((w for w in waves if abs(w - t) <= 1), t)
                waves.setdefault(k, set()).add(c[3])
            if c[1] == "state" and c[4] == "19134" and "aura:on" in c[7] and c[2] != tank:
                fears += 1; fear_t.setdefault(c[2], []).append(int(c[0]) // 1000)
            if c[1] == "state" and c[7].startswith("team_stage:"): incombat[int(c[0]) // 1000] = "in_combat=0" not in c[7]
        nt = {}
        for t, v in waves.items():
            for g in v - {tank}:
                feared = any(t - 12 <= ft <= t - 4 for ft in fear_t.get(g, []))
                nt[t] = "%s:%s" % ("fear" if feared else "walk", "fight" if incombat.get(t - 6) else "idle")
        tot["runs"] += 1; tot["waves"] += len(waves); tot["nontank_waves"] += len(nt); tot["fears"] += fears
        tot["runs_nontank"] += bool(nt)
        print(d, "waves=%d" % len(waves), "nontank=%s" % dict(sorted(nt.items())), "fears_on_nontank=%d" % fears)
print("TOTAL", tot)
