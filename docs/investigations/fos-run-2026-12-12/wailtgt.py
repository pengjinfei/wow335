import gzip, sys
BEAM = {"68873", "70324"}
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    rows = [r for r in rows if len(r) >= 8]
    tank = next((r[2] for r in rows if r[7].startswith("tank_actions")), None)
    seen = set()
    for r in rows:
        if r[4] == "68912" and r[1] == "state" and r[7].startswith("aura:on"):
            t = int(r[0]) // 1000
            if t in seen or t - 1 in seen: continue
            seen.add(t); tgt = r[2]
            hits = [x for x in rows if x[1] == "damage" and x[4] in BEAM and t * 1000 <= int(x[0]) <= t * 1000 + 22000]
            on_t = sum(1 for x in hits if x[3] == tgt); others = len(hits) - on_t
            dead = any(x[1] == "death" and x[2] == tgt and t * 1000 <= int(x[0]) <= t * 1000 + 22000 for x in rows)
            print(f"{d[-34:]:34} t={t} target={'tank' if tgt == tank else tgt} target_ticks={on_t} others_ticks={others} target_died={dead}")
