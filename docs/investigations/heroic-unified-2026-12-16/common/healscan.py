#!/usr/bin/env python3
"""Healer-not-healing scan over full-run event archives (read-only).

Per run (batch/realmN) it samples each second and reports three kinds of episodes:

  nc     team_stage:fighting, a member took creature damage within the last 2 s, healer alive, and the healer's own
         combat flag is false (resource: in_combat=false) or its AI runs the non-combat engine ("nc" strategy set).
  drop   healer seconds whose only executed actions are "drop target" / "dps assist" (the target ping-pong), team
         fighting. cc=1 when a friendly crowd control aura (polymorph/hex/shackle/sap) is on a creature at that time.
  idle   healer in the combat engine and in combat, team fighting, mana above 20%, no cast in progress and no spell
         cast that second except the wand (5019). Banded by the lowest health among living members that second:
         idle_lt65, idle_65_85, idle_85_95. Episodes of consecutive seconds, no gaps.

An episode is consecutive seconds (gaps of 1 s allowed) lasting at least MIN_S. "bad" = a member below 40% or a death
from the episode start to 5 s after its end.

usage: healscan.py <data dir> [--batches 'r*' ...] [--list kind] [--min N]
"""
import argparse
import collections
import fnmatch
import gzip
import json
import re
from pathlib import Path

CC_SPELLS = {118, 12824, 12825, 12826, 28271, 28272, 61305, 61721, 61780, 51514, 9484, 9485, 10955, 6770, 2070, 11297,
             51724}
OK = re.compile(r"A:([^|]+?) - OK")
HP = re.compile(r"hp=(\d+)/(\d+) power_type=\d+ power=(\d+)/(\d+) in_combat=(\w+) alive=(\w+) casting=(\d+)")
IDLE_OK = {"shoot"}
LOOP_OK = {"drop target", "dps assist"}


def scan(events_file, min_s):
    members, tank, healer = set(), None, None
    blank = lambda: dict(stage=None, hp={}, dmg=0, acts=None, deaths=[], hcast=0, hcombat=None, halive=None,  # noqa: E731
                         casts=0, mana=100.0)
    sec = collections.defaultdict(blank)
    engine_changes = []  # (sec, is_nc)
    cc = []  # [start_ms, end_ms, creature]
    open_cc = {}
    act_buf = {}
    rows = []
    for line in gzip.open(events_file, "rt"):
        r = line.rstrip("\n").split("\t", 7)
        if len(r) < 8:
            continue
        rows.append(r)
        if r[1] == "state" and r[7].startswith("resource:"):
            members.add(r[2])
        if r[1] == "state" and tank is None and r[7].startswith("tank_state:"):
            tank = r[2]
        if r[1] == "state" and healer is None and r[7].startswith("heal_actions:"):
            healer = r[2]
    for r in rows:
        t = int(r[0])
        s = t // 1000
        kind, src, dst, text = r[1], r[2], r[3], r[7]
        if kind == "damage":
            if dst in members and src not in members:
                sec[s]["dmg"] += int(r[6] or 0)
        elif kind == "spell":
            if src == healer and r[4] != "5019":
                sec[s]["casts"] += 1
        elif kind == "death":
            if src in members:
                sec[s]["deaths"].append(src)
        elif kind == "state":
            if text.startswith("team_stage:"):
                sec[s]["stage"] = text.split(":", 1)[1].split(" ", 1)[0]
            elif text.startswith("resource:") and src in members:
                m = HP.search(text)
                if m:
                    hp, mx = int(m.group(1)), int(m.group(2))
                    sec[s]["hp"][src] = 100.0 * hp / mx if mx else 0
                    if src == healer:
                        sec[s]["hcombat"] = m.group(5) == "true"
                        sec[s]["halive"] = m.group(6) == "true"
                        sec[s]["hcast"] = int(m.group(7))
                        sec[s]["mana"] = 100.0 * int(m.group(3)) / max(1, int(m.group(4)))
            elif text.startswith("heal_strategies:0:") and src == healer:
                engine_changes.append((s, bool(re.search(r"[ ,]nc(,|$)", text))))
            elif text.startswith("heal_actions:") and src == healer:
                idx, body = text.split(":", 2)[1:]
                if idx == "0":
                    act_buf[s] = body
                else:
                    act_buf[s] = act_buf.get(s, "") + body
            elif text.startswith("aura:on") and src not in members and int(r[4] or 0) in CC_SPELLS:
                m = re.search(r"left=(\d+)", text)
                open_cc[(src, r[4])] = len(cc)
                cc.append([t, t + int(m.group(1)) if m else t + 50000, src])
            elif text.startswith("aura:off") and (src, r[4]) in open_cc:
                cc[open_cc.pop((src, r[4]))][1] = t
    for s, body in act_buf.items():
        sec[s]["acts"] = (set(OK.findall(body)), body.count("--- AI Tick ---") + 1)
    if not sec:
        return []
    last = max(sec)
    nc_now, ci = False, 0
    engine_changes.sort()
    flags = {}
    recent_dmg = collections.deque(maxlen=3)
    for s in range(0, last + 1):
        d = sec.get(s) or blank()
        while ci < len(engine_changes) and engine_changes[ci][0] <= s:
            nc_now = engine_changes[ci][1]
            ci += 1
        recent_dmg.append(d["dmg"])
        fighting = d["stage"] == "fighting"
        alive = d["halive"]
        cc_on = any(a <= s * 1000 + 999 and b >= s * 1000 for a, b, _ in cc)
        tank_pct = d["hp"].get(tank)
        acts = d["acts"]
        f = set()
        if fighting and alive and sum(recent_dmg) > 0:
            if d["hcombat"] is False:
                f.add("nc_flag")
            if nc_now:
                f.add("nc_engine")
            if d["hcombat"] is False or nc_now:
                f.add("nc")
        if fighting and alive and acts and acts[0] and acts[0] <= LOOP_OK:
            f.add("drop")
            if cc_on:
                f.add("drop_cc")
        living = [v for v in d["hp"].values() if v > 0]
        if (fighting and alive and d["hcombat"] and not nc_now and living and d["mana"] > 20
                and d["hcast"] in (0, 5019) and d["casts"] == 0):
            low = min(living)
            if low < 65:
                f.add("idle_lt65")
            elif low < 85:
                f.add("idle_65_85")
            elif low < 95:
                f.add("idle_85_95")
        flags[s] = (f, d, cc_on, tank_pct)
    episodes = []
    for kind in ("nc_flag", "nc_engine", "drop", "idle_lt65", "idle_65_85", "idle_85_95"):
        start = prev = None
        for s in range(0, last + 2):
            on = s in flags and kind in flags[s][0]
            if on:
                if start is None:
                    start = s
                prev = s
            elif start is not None and s - prev > (0 if kind.startswith("idle") else 1):
                need = max(min_s, 4) if kind.startswith("idle") else min_s
                drops = sum(1 for x in range(start, prev + 1) if flags[x][1]["acts"] and "drop target" in flags[x][1]["acts"][0])
                if prev - start + 1 >= need and (kind != "drop" or drops >= 2):
                    lo, dead, cc_any, tank_lo = 100.0, 0, False, 100.0
                    casts = sum(flags[x][1]["casts"] for x in range(start, prev + 1))
                    for x in range(start, min(last, prev + 5) + 1):
                        fx = flags.get(x)
                        if not fx:
                            continue
                        if fx[1]["hp"]:
                            alive_hp = [v for v in fx[1]["hp"].values() if v > 0]
                            if alive_hp:
                                lo = min(lo, min(alive_hp))
                        dead += len(fx[1]["deaths"])
                        if x <= prev:
                            cc_any = cc_any or fx[2]
                            if fx[3]:
                                tank_lo = min(tank_lo, fx[3])
                    episodes.append(dict(kind=kind, start=start, end=prev, secs=prev - start + 1, lo=lo, dead=dead,
                                         cc=cc_any, tank_lo=tank_lo, casts=casts))
                start = None
    return episodes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("--batches", nargs="*", default=["r*", "f*", "v*"])
    ap.add_argument("--list", default="")
    ap.add_argument("--min", type=int, default=3)
    args = ap.parse_args()
    groups = collections.OrderedDict((("baseline", "r"), ("fixed", "fv")))
    agg = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0]))  # n, secs, bad, dead, cc, bad with no healer cast
    runs = collections.Counter()
    for batch in sorted(Path(args.data).iterdir()):
        if not batch.is_dir() or not any(fnmatch.fnmatch(batch.name, p) for p in args.batches):
            continue
        group = "baseline" if batch.name.startswith("r") else "fixed"
        for ev in sorted(batch.glob("realm*/events.tsv.gz")):
            term = ev.parent / "terminal.json"
            scen = json.loads(term.read_text()).get("scenario", "?") if term.exists() else "?"
            scen = scen.replace("heroic-", "").replace("-run-h5g", "").replace("-run-h219", "")
            runs[(group, scen)] += 1
            for e in scan(ev, args.min):
                a = agg[(group, e["kind"])][scen]
                bad = e["lo"] < 40 or e["dead"] > 0
                a[0] += 1
                a[1] += e["secs"]
                a[2] += bad
                a[3] += e["dead"]
                a[4] += e["cc"]
                a[5] += bad and e["casts"] == 0
                if args.list and e["kind"] == args.list:
                    print(f"{batch.name}/{ev.parent.name} {scen} {e['kind']} {e['start']}-{e['end']} s {e['secs']} s "
                          f"min_hp={e['lo']:.1f}% tank_min={e['tank_lo']:.0f}% deaths={e['dead']} cc={int(e['cc'])} healer_casts={e['casts']}")
    for (group, kind), by in sorted(agg.items()):
        print(f"\n== {group} {kind}: episodes / seconds / followed by <40% or death / deaths / friendly-cc-active / bad with 0 healer casts")
        tot = [0, 0, 0, 0, 0, 0]
        for scen in sorted(by):
            a = by[scen]
            print(f"  {scen:8s} runs={runs[(group, scen)]:2d}  {a[0]:4d} {a[1]:6d} {a[2]:4d} {a[3]:3d} {a[4]:4d} {a[5]:4d}")
            tot = [x + y for x, y in zip(tot, a)]
        print(f"  {'total':8s} runs={sum(v for (g, _), v in runs.items() if g == group):2d}  "
              f"{tot[0]:4d} {tot[1]:6d} {tot[2]:4d} {tot[3]:3d} {tot[4]:4d} {tot[5]:4d}")


if __name__ == "__main__":
    main()
