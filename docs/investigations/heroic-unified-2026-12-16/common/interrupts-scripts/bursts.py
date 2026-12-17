"""Tank burst windows per run: >= BURST damage on the tank inside 2 s. For each: attackers, share from monster cast
bars (>=1500 ms spells), tank health before / lowest after, which saves were spent around it, and what was still
available. Saves: Divine Protection 498 (tank, 12 s, Forbearance 120 s), Lay on Hands 48788 (blocked by Forbearance
when self-cast: spell_paladin.cpp CheckCast), Pain Suppression 33206 (priest), Ardent Defender proc 66235 (passive).

usage: bursts.py <data dir> > bursts.tsv
"""
import gzip, json, sys, bisect
from pathlib import Path
from collections import defaultdict
root = Path(sys.argv[1]); BURST = 12000; WIN = 2000
SAVES = {"498": "DP", "48788": "LoH", "33206": "PS", "66235": "AD", "642": "DS"}
CD = {"DP": 120000, "PS": 144000, "AD": 120000, "LoH": 900000}
print("batch\trealm\tscenario\tgroup\tt\tdmg2s\tn_att\tcastbar_dmg\tmelee_dmg\thp_before\tmaxhp\tmin_pct\tsaves_used\tsaves_ready_before\tforbearance\tdied\tsince_prev_burst_s\ttop_sources")
for lane in sorted(root.glob("*/realm*")):
    ev = lane / "events.tsv.gz"
    if not ev.exists(): continue
    batch = lane.parent.name; group = "base" if batch.startswith("r") else "fix"
    scen = json.load(open(lane / "terminal.json")).get("scenario", "?").replace("heroic-", "").split("-run")[0]
    tank = None; hits = []; hp = []; saves = defaultdict(list); barspells = set(); deaths = []; forb = []  # forb: (t_on, t_off)
    cdleft = defaultdict(list)
    for line in gzip.open(ev, "rt", errors="replace"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8: continue
        t, kind, src, dst, spell, entry, amount, text = p; t = int(t)
        if kind == "state":
            if text.startswith("tank_state:"): tank = tank or src
            elif text.startswith("resource:") and src == tank:
                a, b = text.split("hp=")[1].split()[0].split("/"); hp.append((t, int(a), int(b)))
            elif text.startswith("cd:") and spell in SAVES:
                cdleft[SAVES[spell]].append((t, int(text.split("left=")[1].split()[0])))
            elif text.startswith("aura:on") and spell == "25771" and src == tank:
                forb.append((t, t + int(text.split("left=")[1].split()[0])))
        elif kind == "spell":
            if entry != "0":
                if "cast_ms=" in text and int(text.split("cast_ms=")[1].split()[0]) >= 1500: barspells.add((src, spell))
            elif spell in SAVES and (dst == tank or src == tank):
                saves[SAVES[spell]].append(t)
        elif kind == "damage" and entry != "0" and dst == tank:
            hits.append((t, src, spell, entry, int(amount)))
        elif kind == "death" and src == tank: deaths.append(t)
    if not hits: continue
    ts = [h[0] for h in hits]
    i = 0; bursts = []; last_end = -10**9
    while i < len(hits):
        j = bisect.bisect_right(ts, ts[i] + WIN)
        s = sum(h[4] for h in hits[i:j])
        if s >= BURST and ts[i] > last_end:
            # extend: best 2 s window starting within next 1.5 s
            best = (s, i, j)
            k = i + 1
            while k < len(hits) and ts[k] <= ts[i] + 1500:
                jj = bisect.bisect_right(ts, ts[k] + WIN); ss = sum(h[4] for h in hits[k:jj])
                if ss > best[0]: best = (ss, k, jj)
                k += 1
            bursts.append(best); last_end = ts[best[2] - 1] + 3000; i = best[2]
        else: i += 1
    prev = None
    for s, a, b in bursts:
        t0, t1 = ts[a], ts[b - 1]
        w = hits[a:b]
        bar = sum(h[4] for h in w if (h[1], h[2]) in barspells); melee = sum(h[4] for h in w if h[2] == "0")
        hi = bisect.bisect_left(hp, (t0,)) - 1
        before = hp[hi] if hi >= 0 else (0, 0, 1)
        mn = min((x[1] for x in hp[hi + 1:] if x[0] <= t1 + 2500), default=before[1])
        used = sorted({n for n, l in saves.items() for x in l if t0 - 1000 <= x <= t1 + 3000})
        ready = []
        for n in ("DP", "PS", "AD", "LoH"):
            last = [x for x in saves[n] if x < t0 - 1000]
            if not last or last[-1] + CD[n] <= t0: ready.append(n)
        fb = int(any(x[0] <= t0 <= x[1] for x in forb))
        died = int(any(t0 <= d <= t1 + 5000 for d in deaths))
        src = defaultdict(int)
        for h in w: src[(h[3], h[2])] += h[4]
        top = ",".join(f"{e}/{sp}:{v}" for (e, sp), v in sorted(src.items(), key=lambda x: -x[1])[:4])
        print("\t".join(map(str, [batch, lane.name, scen, group, t0, s, len({h[1] for h in w}), bar, melee, before[1], before[2],
                                  f"{100.0*mn/max(1,before[2]):.1f}", "+".join(used) or "-", "+".join(ready) or "-", fb, died,
                                  f"{(t0-prev)/1000:.0f}" if prev else "", top])))
        prev = t0
