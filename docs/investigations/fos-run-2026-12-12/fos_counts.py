#!/usr/bin/env python3
"""FoS per-change counts for one or more realm dirs (events.tsv.gz). One line per run, then totals.

  A  tank Wailing Souls beam ticks (68873/70324 on the tank), per Wailing episode
  W  beam ticks on the player Wailing Souls picked, per episode
  C  members (not feared) more than 10 yd 2D from Bronjahm at the first Soulstorm tick
  D  Soulstorm ticks on a feared member within 6 s after Fear (68950) lands; Tremor Totem casts (8143)
  E  Phantom Blast (70322) hits inside Mirrored Soul windows / all hits
  F1 first victim of pack 180 is the tank (1/0)
  F2 patrol 840 engaged after Bronjahm engaged (1/0)
usage: fos_counts.py <realm dir>...
"""
import gzip, math, re, sys, collections

BEAM, STORM, FEAR, BLAST, MIRROR = {"68873", "70324"}, "69049", "68950", "70322", "69051"
P180 = {"201712", "201726", "201766", "201676"}
WATCH, BRON = {"201706", "201764"}, "201707"
tot = collections.Counter()
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    rows = [r for r in rows if len(r) >= 8]
    tank = next((r[2] for r in rows if r[7].startswith("tank_actions")), None)
    wail = []
    for r in rows:
        if r[4] == "68912" and r[1] == "state" and r[7].startswith("aura:on") and not (wail and int(r[0]) - wail[-1] < 10000):
            wail.append(int(r[0]))
    a = [sum(1 for r in rows if r[1] == "damage" and r[4] in BEAM and r[3] == tank and t <= int(r[0]) <= t + 22000)
         for t in wail]
    storms = [int(r[0]) for r in rows if r[1] == "damage" and r[4] == STORM]
    # C: members (not feared) more than 10 yd 2D from Bronjahm at the first storm tick (last sampled positions)
    c = None
    if storms:
        t0, boss, pos, feared = storms[0], None, {}, set()
        for r in rows:
            if int(r[0]) > t0: break
            if r[5] == "36497" and r[7].startswith("unit:pos="):
                boss = tuple(map(float, r[7][9:].split(" ")[0].split(",")[:2]))
            if r[1] == "state" and r[7].startswith("pos:"):
                pos[r[2]] = tuple(map(float, r[7][4:].split(",")[:2]))
            if r[4] == FEAR and r[1] == "state":
                (feared.add if r[7].startswith("aura:on") else feared.discard)(r[2])
        c = sum(1 for m, p in pos.items() if m not in feared and boss and math.dist(p, boss) > 10)
    # W: beam ticks on the player Wailing Souls picked (68912 holder), per episode
    w = []
    for t in wail:
        tgt = next(r[2] for r in rows if r[4] == "68912" and int(r[0]) == t)
        w.append(sum(1 for r in rows if r[1] == "damage" and r[4] in BEAM and r[3] == tgt and t <= int(r[0]) <= t + 22000))
    # aura rows carry the holder in src
    fears = [(int(r[0]), r[2]) for r in rows if r[4] == FEAR and r[1] == "state" and r[7].startswith("aura:on")]
    dd = sum(1 for t, m in fears for r in rows
             if r[1] == "damage" and r[4] == STORM and r[3] == m and t <= int(r[0]) <= t + 6000)
    tremor = sum(1 for r in rows if r[1] == "spell" and r[4] == "8143")
    mon = [int(r[0]) for r in rows if r[4] == MIRROR and r[1] == "state" and r[7].startswith("aura:on") and r[2] == r[3]]
    hits = [int(r[0]) for r in rows if r[1] == "damage" and r[4] == BLAST]
    e_in = sum(1 for h in hits if any(m <= h <= m + 8500 for m in mon))
    eng = {}
    for r in rows:
        if "creature_engage" in r[7]:
            m = re.search(r"spawn_id=(\d+)", r[7])
            if m and m.group(1) not in eng:
                eng[m.group(1)] = (int(r[0]), r[3])
    first180 = min((eng[s] for s in P180 if s in eng), default=None)
    f1 = None if first180 is None else int(first180[1] == tank)
    wt = [eng[s][0] for s in WATCH if s in eng]
    f2 = None if BRON not in eng or not wt else int(min(wt) > eng[BRON][0])
    deaths = sum(1 for r in rows if r[1] == "death")
    name = d.rstrip("/").split("/investigations/")[-1]
    print(f"{name[-58:]:58} A={a} W={w} C={c} D={dd}/{len(fears)}fear tremor={tremor} E={e_in}/{len(hits)} F1={f1} F2={f2} deaths={deaths}")
    tot["A"] += sum(a); tot["A_n"] += len(a); tot["W"] += sum(w)
    if c is not None: tot["C_out"] += c; tot["C_n"] += 1
    tot["D"] += dd; tot["fears"] += len(fears); tot["tremor"] += tremor
    tot["E_in"] += e_in; tot["E"] += len(hits)
    if f1 is not None: tot["F1"] += f1; tot["F1_n"] += 1
    if f2 is not None: tot["F2"] += f2; tot["F2_n"] += 1
    tot["deaths"] += deaths; tot["runs"] += 1
print("TOTAL", dict(tot))
