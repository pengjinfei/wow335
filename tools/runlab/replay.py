#!/usr/bin/env python3
"""Replay one run as a self-contained HTML page: a top-down map with a time slider, to scrub to a wipe and watch it.

Input is one archived run (realmN/events.tsv.gz, as segments.py reads). Drawn from the archive alone:
  members    position and resources every second (pos:/resource: rows), cast bar, dead/alive, 10 s trail;
  enemies    only where the archive has a position: creature_engage (engage spot, victim), combat_holder,
             and the killer in death_snapshot. Between those there is no enemy position (raidtest does not sample it);
  events     damage, heals, casts, deaths, tank/heal action lists, team stage, route progress, falls, teleports;
  timeline   fighting bands, deaths, wipes; "collapse" = first death within 60 s before a wipe's last death.
Optional: --route draws nodes/packs/bosses, --dbc names spells, --names (read-only mysql defaults) names creatures.

usage: replay.py <realm dir | events.tsv.gz> [--route R] [--dbc Spell.dbc] [--names ro.cnf] [-o out.html]
"""
import argparse
import bisect
import gzip
import json
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import segments  # noqa: E402

COLLAPSE_WINDOW_MS = 60000  # wipe-moment rule: first death in the 60 s before the last one
WIPE_GAP_MS = 60000         # deaths further apart than this belong to different wipes
RESOURCE = re.compile(r"hp=(\d+)/(\d+) power_type=(\d+) power=(\d+)/(\d+).*?alive=(\w+)(?: casting=(\d+) left_ms=(\d+))?")
POS = re.compile(r"pos=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)")
KILLER = re.compile(r"killer_pos=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)")
ACTION_CHARS = 1500
DBC_NAME_FIELD = 136  # Spell.dbc 3.3.5: first of 16 locale name columns


def spell_names(dbc, ids):
    """{id: name} for the given spell ids, from a 3.3.5 Spell.dbc (first non-empty locale)."""
    if not dbc or not ids:
        return {}
    b = Path(dbc).read_bytes()
    _, n, _, size, _ = struct.unpack_from("<4s4I", b)
    strings = 20 + n * size
    out = {}
    for i in range(n):
        rec = 20 + i * size
        sid = struct.unpack_from("<I", b, rec)[0]
        if sid in ids:
            off = next((o for o in struct.unpack_from("<16I", b, rec + DBC_NAME_FIELD * 4) if o), 0)
            out[sid] = b[strings + off:b.index(b"\0", strings + off)].decode("utf8", "replace")
    return out


def load_route(path):
    nodes, items = [], []
    for line in Path(path).read_text().splitlines():
        body, _, comment = line.partition("#")
        f = body.split()
        if len(f) >= 5 and f[0] in ("node", "pack", "boss", "summoned", "gossip"):
            x, y, z = map(float, f[2:5])
            if f[0] == "node":
                nodes.append([x, y, z])
            else:
                radius = next((float(v[7:]) for v in f if v.startswith("radius=")), 0.0)
                items.append([f[0], float(f[1]), x, y, z, radius, comment.strip()])
    return {"nodes": nodes, "items": items}


def load_specs(realm_dir):
    specs = {}
    for roster in sorted(Path(realm_dir).glob("rosters/*.tsv")):
        kv = dict(line.split("\t", 1) for line in roster.read_text().splitlines() if "\t" in line)
        low = re.search(r"Low: (\d+)", kv.get("guid", ""))
        if low:
            specs[low[1]] = kv.get("spec", "")
    return specs


def wipes(deaths, members, res):
    """[(collapse_ms, last_death_ms)] whenever every member is down: died in the last WIPE_GAP_MS or still lying dead.

    A member that died earlier and was never revived still counts (its resource rows say alive=false). The collapse
    point is the first death within COLLAPSE_WINDOW_MS before the last one.
    """
    def lying_dead(m, t):
        rows = res.get(m, [])
        i = bisect.bisect_right(rows, [t, float("inf")]) - 1
        return i >= 0 and not rows[i][6]

    out, cluster = [], []
    for t, who in sorted(deaths):
        cluster = [(ct, w) for ct, w in cluster if t - ct <= WIPE_GAP_MS] + [(t, who)]
        if out and t - out[-1][1] <= WIPE_GAP_MS:  # a member revived and died again inside the same wipe
            continue
        if all(m in {w for _, w in cluster} or lying_dead(m, t) for m in members):
            out.append((min(ct for ct, _ in cluster if ct >= t - COLLAPSE_WINDOW_MS), t))
            cluster = []
    return out


def build(events_file, specs=None):
    """Parse one archive into the page's payload (spell/creature names filled in by the caller)."""
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events_file, "rt")]
    rows = [r + [""] * (8 - len(r)) for r in rows]
    members = sorted({r[2] for r in rows if r[1] == "state" and r[7].startswith("resource:")})
    mset = set(members)
    pos = {m: [] for m in members}
    res = {m: [] for m in members}
    events, enemies, stages, deaths, entries, spells = [], [], [], [], set(), set()
    last_stage = None
    for t_, kind, src, dst, spell, entry, amount, extra in rows:
        t = int(t_)
        if kind == "state":
            key, _, rest = extra.partition(":")
            if key == "pos" and src in mset:
                pos[src].append([t] + [round(float(v), 2) for v in rest.split(",")])
            elif key == "resource" and src in mset:
                m = RESOURCE.search(rest)
                if m:
                    hp, mhp, pt, pw, mpw, alive, cast, left = m.groups()
                    cast, left = int(cast or 0), int(left or 0)
                    res[src].append([t, int(hp), int(mhp), int(pt), int(pw), int(mpw), alive == "true", cast, left])
                    if cast:
                        spells.add(cast)
            elif key == "team_stage":
                stage = rest.split()[0]
                if stage != last_stage:
                    stages.append([t, stage])
                    events.append([t, "stage", src, dst, 0, 0, extra])
                    last_stage = stage
            elif key in ("creature_engage", "combat_holder"):
                p = POS.search(rest)
                if p:
                    enemies.append([t, key, src, dst, int(entry), *map(float, p.groups())])
                entries.add(entry)
                events.append([t, "engage" if key == "creature_engage" else "holder", src, dst, 0, int(entry), extra[:240]])
            elif key in ("tank_actions", "heal_actions"):
                part, _, text = rest.partition(":")  # long lists are split into numbered chunks of one row each
                last = events[-1] if events else None
                if part != "0" and last and last[:3] == [t, "action", src]:
                    last[6] = (last[6] + text)[:ACTION_CHARS]
                else:
                    events.append([t, "action", src, dst, 0, 0, text[:ACTION_CHARS]])
            elif key == "tank_state":
                events.append([t, "tstate", src, dst, 0, int(entry), rest])
            elif key == "heal":
                events.append([t, "heal", src, dst, 0, int(amount), ""])
            elif key in ("route_progress", "fall_detect", "teleport", "cast_cancel", "phase=route_start"):
                events.append([t, "misc", src, dst, int(spell), 0, extra[:240]])
        elif kind == "damage":
            spells.add(int(spell))
            entries.add(entry)
            events.append([t, "damage", src, dst, int(spell), int(amount), entry])
        elif kind == "spell":
            spells.add(int(spell))
            events.append([t, "cast", src, dst, int(spell), 0, entry])
        elif kind == "death":
            if src in mset:
                deaths.append((t, src))
            k = KILLER.search(extra)
            if k:
                enemies.append([t, "killer", dst, src, 0, *map(float, k.groups())])
            events.append([t, "death", src, dst, 0, 0, extra[:240]])
    specs = specs or {}
    return {
        "members": [{"guid": m, "spec": specs.get(m, "")} for m in members],
        "pos": pos, "res": res, "events": events, "enemies": enemies, "stages": stages,
        "deaths": sorted(deaths), "wipes": wipes(deaths, mset, res),
        "end": max(int(r[0]) for r in rows) if rows else 0,
        "spellIds": sorted(s for s in spells if s), "entries": sorted(e for e in entries if e not in ("", "0")),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run", help="realm dir of an archived run, or its events.tsv.gz")
    parser.add_argument("--route")
    parser.add_argument("--dbc", help="Spell.dbc for spell names (e.g. data/world/dbc/Spell.dbc)")
    parser.add_argument("--names", help="mysql defaults file (read-only account) for creature names")
    parser.add_argument("-o", "--out")
    args = parser.parse_args()

    run = Path(args.run)
    events_file = run / "events.tsv.gz" if run.is_dir() else run
    data = build(events_file, load_specs(events_file.parent))
    data["spells"] = spell_names(args.dbc, set(data.pop("spellIds")))
    data["names"] = segments.entry_names(args.names, data.pop("entries"))
    data["route"] = load_route(args.route) if args.route else {"nodes": [], "items": []}
    data["title"] = str(events_file.parent)

    page = (Path(__file__).parent / "replay.html").read_text()
    page = page.replace("/*DATA*/null", json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/"))
    out = Path(args.out) if args.out else events_file.parent / "replay.html"
    out.write_text(page)
    print(f"{out}  members={len(data['members'])} deaths={len(data['deaths'])} wipes={len(data['wipes'])} "
          f"events={len(data['events'])} enemy_marks={len(data['enemies'])}")


if __name__ == "__main__":
    main()
