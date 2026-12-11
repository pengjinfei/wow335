#!/usr/bin/env python3
"""Trace a death second by second: who moved, who came within reach, what hit, and whether the hitter was aiming at
the victim or at someone else (splash: Cleave, cones, volleys). Run it on every wipe before any cross-batch tally.

For each wipe (or each death with --deaths) of one archived run, from --before seconds before the first death of the
collapse to that death:
  per second  victim hp, how far the victim and the tank moved and the gap between them, enemies within --reach yd of
              the victim (entry, distance, whom each is attacking), the tank's executed actions (tank_actions "- OK");
  hits        every damage on the victim: source, spell, amount, classified as below;
  summary     damage split targeted/splash by source, and who closed the gap: yd the victim moved toward the tank vs
              yd the tank moved toward the victim.
Names come from rosters (spec), Spell.dbc and, with --names (read-only mysql defaults), creature_template.

Hits are DOT (a periodic tick), TARGETED (the source was attacking him, or any melee swing), SPLASH (an area or
chained spell, per Spell.dbc, while the source attacked someone else: Cleave, volleys) or CAST (a single-target spell
aimed at him while the source meleed someone else). Victims come from 1 s samples: a switch inside the second can
mislabel one spell hit.

usage: wipe_trace.py <realm dir | events.tsv.gz> [--names ro.cnf] [--before 15] [--reach 10] [--deaths] [--at SEC]
"""
import argparse
import bisect
import collections
import math
import os
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import anomalies  # noqa: E402
import replay  # noqa: E402

OK = re.compile(r"A:([^|]+?) - OK")
AURA_FIELD = 95  # Spell.dbc 3.3.5: EffectApplyAuraName[3]
RADIUS_FIELD, CHAIN_FIELD = 92, 104  # EffectRadiusIndex[3], EffectChainTarget[3]


def at(samples, t):
    """Latest sample at or before t (samples sorted by their first field), or None."""
    i = bisect.bisect_right(samples, [t, float("inf")]) - 1
    return samples[i] if i >= 0 else None


def spell_kinds(dbc, ids):
    """(periodic, area) spell ids among ids, from Spell.dbc 3.3.5: periodic = a periodic damage aura (3 damage, 53 leech,
    89 damage %), its ticks are DOTs; area = an effect with a radius or chained to more than one target (Cleave, volleys)."""
    periodic, area = set(), set()
    if not dbc or not ids:
        return periodic, area
    _, n, _, size, _ = struct.unpack_from("<4s4I", dbc)
    for i in range(n):
        rec = 20 + i * size
        sid = struct.unpack_from("<I", dbc, rec)[0]
        if sid not in ids:
            continue
        if {3, 53, 89} & set(struct.unpack_from("<3I", dbc, rec + AURA_FIELD * 4)):
            periodic.add(sid)
        if any(struct.unpack_from("<3I", dbc, rec + RADIUS_FIELD * 4)) or \
                max(struct.unpack_from("<3I", dbc, rec + CHAIN_FIELD * 4)) > 1:
            area.add(sid)
    return periodic, area


def victim_at(unit, t):
    """Whom the unit was attacking at t: its last sample within 2.5 s, else None."""
    s = at(unit["s"], t)
    return s[11] if s and t - s[0] <= 2500 else None


def classify(data, victim, e, label):
    """DOT (a periodic tick), TARGETED (its victim was him, or a melee swing: that always lands on the victim, so a
    mismatch is a switch inside the 1 s sample), SPLASH (an area or chained spell while attacking someone else: Cleave,
    volleys), CAST (a single-target spell aimed at him while meleeing someone else: Ice Shot, Shadow Bolt)."""
    if e[2] in data["pos"]:
        return "member"
    if e[4] in data.get("periodic", ()):
        return "DOT"
    src = data["units"].get(e[2])
    if not src:
        return "?"
    target = victim_at(src, e[0])
    if target == victim or not e[4]:
        return "TARGETED"
    if e[4] in data.get("area", ()):
        return f"SPLASH(on {label(target)})"
    return f"CAST(on him; meleeing {label(target)})"


def trace(data, victim, death_t, before_ms, reach, tank, names, spells, label):
    pos, res, units = data["pos"], data["res"], data["units"]
    t0 = death_t - before_ms
    out = [f"== {label(victim)} died at {death_t / 1000:.1f} s; tank {label(tank)}; window {t0 / 1000:.1f}-"
           f"{death_t / 1000:.1f} s"]
    acts = collections.defaultdict(list)
    for e in data["events"]:
        if e[1] == "action" and e[2] == tank and t0 - 1000 <= e[0] <= death_t:
            acts[e[0] // 1000].extend(OK.findall(e[6]))
    hits = [e for e in data["events"] if e[1] == "damage" and e[3] == victim and t0 <= e[0] <= death_t + 100]
    split = collections.Counter()
    steps = []  # (sec, gap, closed by the victim's step, closed by the tank's step)
    prev = None
    for sec in range(t0 // 1000, death_t // 1000 + 1):
        t = sec * 1000 + 999
        v, k, r = at(pos[victim], t), at(pos.get(tank, []), t), at(res[victim], t)
        if not v or not k:
            continue
        gap = math.dist(v[1:3], k[1:3])
        moved = ""
        if not prev:
            steps.append((sec, gap, 0.0, 0.0))
        else:
            pv, pk = prev
            dv, dk = math.dist(pv[1:3], v[1:3]), math.dist(pk[1:3], k[1:3])
            # toward = how much of the gap each one's own step closed (positive) or opened (negative)
            by_v = math.dist(pv[1:3], pk[1:3]) - math.dist(v[1:3], pk[1:3])
            by_k = math.dist(pv[1:3], pk[1:3]) - math.dist(pv[1:3], k[1:3])
            steps.append((sec, gap, by_v, by_k))
            moved = f" moved v{dv:4.1f} t{dk:4.1f} (gap {'+' if by_v + by_k < 0 else '-'}{abs(by_v + by_k):.1f})"
        prev = (v, k)
        near = []
        for guid, u in units.items():
            s = at(u["s"], t)
            if not s or t - s[0] > 2500 or not s[7] or not s[9]:
                continue
            d = math.dist(v[1:3], s[1:3])
            if d <= reach:
                near.append((d, f"{names.get(u['entry'], u['entry'])}#{guid[-3:]}@{d:.0f}->{label(s[11])}"))
        hp = f"{r[1]}/{r[2]}" if r else "?"
        line = f"{sec:5d} hp {hp:>11} gap {gap:5.1f}{moved}"
        if near:
            line += " | near: " + ", ".join(n for _, n in sorted(near)[:6]) + (" ..." if len(near) > 6 else "")
        if acts.get(sec):
            line += " | tank did: " + ", ".join(dict.fromkeys(acts[sec]))
        out.append(line)
        for e in hits:
            if sec * 1000 <= e[0] < sec * 1000 + 1000:
                kind = classify(data, victim, e, label)
                who = names.get(e[6], e[6]) if e[2] not in pos else label(e[2])
                out.append(f"      {e[0] / 1000:.1f} hit {e[5]:>6} {who}#{e[2][-3:]} "
                           f"{spells.get(e[4], e[4]) if e[4] else 'melee'} {kind}")
                split[(kind.split("(")[0], who, spells.get(e[4], e[4]) if e[4] else "melee")] += e[5]
    total = sum(split.values()) or 1
    out.append("   damage in window: " + "; ".join(
        f"{k[0]} {k[1]} {k[2]} {v} ({100 * v / total:.0f}%)" for k, v in split.most_common(8)))
    if steps:  # from the widest gap in the window to the death: whose steps brought them together
        i = max(range(len(steps)), key=lambda j: steps[j][1])
        after = steps[i + 1:]
        out.append(f"   gap {steps[i][1]:.1f} yd at {steps[i][0]} s -> {steps[-1][1]:.1f} at death; closed by the victim "
                   f"{sum(x[2] for x in after):+.1f} yd, by the tank {sum(x[3] for x in after):+.1f} yd")
    return out


def evade_lines(episodes, death_t, names, window_ms=180000):
    """anomalies.creature_evade episodes in the window before a death: a boss evading and regenerating looks like a
    damage shortfall in every other view (hor ah219 realm 8: Falric 10% -> 77%)."""
    return [f"   creature evaded every group hit: {names.get(key.split()[1], key)} ({key}) {start / 1000:.1f}-"
            f"{stop / 1000:.1f} s, {detail}" for key, start, stop, detail in episodes
            if death_t - window_ms <= stop and start <= death_t]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("run")
    p.add_argument("--names", default=os.environ.get("WOW335_MYSQL_RO_DEFAULTS"))
    p.add_argument("--before", type=float, default=15)
    p.add_argument("--reach", type=float, default=10)
    p.add_argument("--deaths", action="store_true", help="trace every member death, not only each wipe's first")
    p.add_argument("--at", type=float, help="trace the member death nearest this second")
    a = p.parse_args()
    run = Path(a.run)
    events_file = run / "events.tsv.gz" if run.is_dir() else run
    specs = replay.load_specs(events_file.parent)
    data = replay.build(events_file, specs)
    tanks = collections.Counter(e[2] for e in data["events"] if e[1] == "tstate")
    tank = tanks.most_common(1)[0][0] if tanks else ""
    dbc = replay.ROOT / "data/world/dbc/Spell.dbc"
    dbc_bytes = dbc.read_bytes() if dbc.exists() else b""
    spells = replay.spell_names(dbc_bytes, set(data["spellIds"]))
    data["periodic"], data["area"] = spell_kinds(dbc_bytes, set(data["spellIds"]))
    names = replay.creature_names(a.names, data["entries"])[0] if a.names else {}

    def label(guid):
        return f"{specs.get(guid) or 'member'}:{guid}" if guid in data["pos"] else (guid or "-")

    deaths = data["deaths"]
    if a.at is not None:
        picks = [min(deaths, key=lambda d: abs(d[0] - a.at * 1000))] if deaths else []
    elif a.deaths:
        picks = deaths
    else:
        picks = [next(d for d in deaths if d[0] >= collapse) for collapse, _ in data["wipes"]]
    if not picks:
        print("no deaths" if not deaths else "no wipes (use --deaths or --at)")
    evades = anomalies.scan(events_file)["creature_evade"] if picks else []
    for t, who in picks:
        print("\n".join(trace(data, who, t, int(a.before * 1000), a.reach, tank, names, spells, label)
                        + evade_lines(evades, t, names)))


if __name__ == "__main__":
    main()
