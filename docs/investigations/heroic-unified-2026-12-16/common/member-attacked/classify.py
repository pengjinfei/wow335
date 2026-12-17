"""Members meleed away from the tank: every tauntgap.py episode (two or more melee swings on one non-tank member,
swings at most 6 s apart, damage >= --min-damage) with where the tank was and why nothing took the creature off.

Per episode, from the archive alone:
  gap        victim-tank distance (2-D) at the first swing, and its median over the episode
  origin     first:idle   the main creature's first victim was a non-tank and the group was out of combat
             first:fight  ... a non-tank, the group already fighting (an add that never was the tank's)
             switch       its first victim (creature_engage) was the tank
  pull       seconds of the episode the tank's action list shows the pull multiplier zeroing its actions
  los        offline static line of sight tank -> victim on the vmap collision models, at the first swing / at the
             median-gap second ("-" when the gap is under 10 yd)
  opened     who opened the gap in the 10 s before the first swing: tank, victim, both, or static (it was there)
  tank_ic    share of the episode the tank itself was in combat (resource rows)
  vmove/tmove  how far the victim / the tank moved during the episode, and how much of the gap each closed
  taunts     Hand of Reckoning on one of its creatures, Righteous Defense on the victim, during the episode
  cd         seconds left on Hand of Reckoning / Righteous Defense at the first swing
Category (first that applies): fixate (scripted lock no taunt answers), tank-dead, near (median gap <= 10 yd: the
member stands with the tank, not this phenomenon), pull-lock (the pull multiplier in the tank's action list in two
of the first seconds), tank-idle (the tank itself not in combat for most of it: the party-taunt trigger returns
early), range (median gap > 30 yd, the limit in PaladinActions.cpp), los (static sight tank -> victim open for less
than half of it), cooldown (both taunts cooling at the first swing for 3 s on), answered (a taunt went out within
3 s), late (a taunt after 3 s), none (in range, in sight, a taunt ready, never used).
origin: first:idle / first:fight = the main creature's first victim was a non-tank, the group out of combat /
already fighting; switch = its first victim was the tank.

usage: classify.py <batch or realm dir>... [--min-damage N] [--tsv]
"""
import collections
import gzip
import json
import math
import statistics
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
import los as vlos  # noqa: E402

HOR, RD, CD, GAP = "62124", "31789", 8.0, 6.0
FIXATE = {"49026", "52537"}
_tri_cache = {}


def sight(map_id, a, b):
    """True when the static collision models leave a -> b open (eye height 2 yd)."""
    box = (min(a[0], b[0]) - 2, min(a[1], b[1]) - 2, max(a[0], b[0]) + 2, max(a[1], b[1]) + 2)
    key = (map_id, tuple(int(v // 40) for v in box))
    if key not in _tri_cache:
        big = (box[0] // 40 * 40 - 45, box[1] // 40 * 40 - 45, box[2] // 40 * 40 + 85, box[3] // 40 * 40 + 85)
        _tri_cache[key] = vlos.triangles(map_id, big, -5000, 5000)
    a2, b2 = (a[0], a[1], a[2] + 2.0), (b[0], b[1], b[2] + 2.0)
    lo = [min(a2[i], b2[i]) - 0.1 for i in range(3)]
    hi = [max(a2[i], b2[i]) + 0.1 for i in range(3)]
    for tri, _ in _tri_cache[key]:
        if any(max(v[i] for v in tri) < lo[i] or min(v[i] for v in tri) > hi[i] for i in range(3)):
            continue
        if vlos.hit(a2, b2, tri) is not None:
            return False
    return True


def at(series, t):
    """Last sample of [(t, value)] at or before t."""
    best = None
    for ts, v in series:
        if ts > t:
            break
        best = v
    return best


def scan(lane, floor):
    tank, members, select, hor, rds, open_, done, fix = None, set(), [], [], [], {}, [], []
    pos = collections.defaultdict(list)       # guid -> [(t, (x, y, z))]
    engage = {}                               # creature -> (t, victim, fighting)
    targets = collections.defaultdict(list)   # creature -> [(t, target)]
    mobpos = collections.defaultdict(list)
    pulls, stage, along, map_id, fighting, tank_alive = [], [], [], 0, False, []
    tank_ic, tank_eng = [], []
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
        t = int(t) / 1000
        if text.startswith("resource:"):
            members.add(src)
            if src == tank:
                tank_alive.append((t, "alive=true" in text))
                tank_ic.append((t, "in_combat=true" in text))
        elif text.startswith("resource:") and False:
            pass
        elif text.startswith("pos:"):
            pos[src].append((t, tuple(map(float, text[4:].split(",")))))
            map_id = int(amount) or map_id
        elif text.startswith("tank_state:"):
            tank = tank or src
            select.append((t, dst))
            tank_eng.append((t, "engine=0" in text))
        elif text.startswith("tank_actions:"):
            if "Multiplier pull made action" in text or "A:pull action - FAILED" in text or "A:pull action - OK" in text:
                pulls.append(t)
        elif text.startswith("team_stage:"):
            fighting = text.startswith("team_stage:fighting")
        elif text.startswith("route_progress:along="):
            along.append((t, int(text[21:].split()[0])))
        elif text.startswith("creature_engage:"):
            engage.setdefault(src, (t, dst, fighting, text.split("victim_dist=")[1].split()[0]))
        elif text.startswith("unit:"):
            targets[src].append((t, dst))
            p = text[9:].split(" ")[0].split(",")
            mobpos[src].append((t, tuple(map(float, p))))
            if "combat=false" in text:
                engage.pop(src, None)  # left combat: the next engage is a new fight
        elif kind == "spell" and spell in FIXATE:
            fix.append((t, src, dst))
        elif kind == "spell" and src == tank and spell == HOR:
            hor.append((t, dst))
        elif kind == "spell" and src == tank and spell == RD:
            rds.append((t, dst))
        elif kind == "damage" and spell == "0" and int(entry or 0) and dst in members and dst != tank and int(amount):
            ep = open_.get(dst)
            if ep and t - ep["end"] > GAP:
                done.append(open_.pop(dst))
                ep = None
            if not ep:
                ep = open_[dst] = dict(mobs=collections.Counter(), entry=entry, who=dst, start=t, end=t, hits=0,
                                       damage=0, eng={})
            ep["mobs"][src] += int(amount)
            if src not in ep["eng"]:
                ep["eng"][src] = engage.get(src)
                ep.setdefault("tgt_before", {})[src] = any(g == tank for ts, g in targets[src][-60:]
                                                           if engage.get(src) and ts >= engage[src][0])
            ep.update(end=t, hits=ep["hits"] + 1, damage=ep["damage"] + int(amount))
        elif kind == "death" and src in open_:
            open_[src]["died"] = True
            done.append(open_.pop(src))
    specs = {}
    for f in (lane / "rosters").glob("*.tsv"):
        d = dict(l.split("\t", 1) for l in f.read_text().splitlines() if "\t" in l)
        specs[d["guid"].split("Low: ")[1]] = d["spec"]
    for ep in done + list(open_.values()):
        if ep["hits"] < 2 or ep["damage"] < floor:
            continue
        s, e, who = ep["start"], ep["end"], ep["who"]
        ep["spec"] = specs.get(who, "?")
        ep["map"] = map_id
        ep["along"] = at(along, s) or 0
        ep["fixate"] = any(s - 12 <= t <= e and ((a in ep["mobs"] and b == who) or (a == who and b in ep["mobs"]))
                           for t, a, b in fix)
        gaps = []
        for ts, p in pos[who]:
            if s - 0.99 <= ts <= e + 0.99:
                q = at(pos[tank], ts + 0.5)
                if q:
                    gaps.append((ts, math.dist(p[:2], q[:2]), p, q))
        if not gaps:
            continue
        ep["gap0"] = gaps[0][1]
        ep["gapmed"] = statistics.median(g[1] for g in gaps)
        ep["gapend"] = gaps[-1][1]
        v0, v1, t0, t1 = gaps[0][2], gaps[-1][2], gaps[0][3], gaps[-1][3]
        ep["vmove"] = math.dist(v0[:2], v1[:2])
        ep["tmove"] = math.dist(t0[:2], t1[:2])
        # how much of the starting gap each side closed: projection of its displacement on the line between them
        if ep["gap0"] > 0.1:
            ux, uy = (t0[0] - v0[0]) / ep["gap0"], (t0[1] - v0[1]) / ep["gap0"]
            ep["vclose"] = (v1[0] - v0[0]) * ux + (v1[1] - v0[1]) * uy
            ep["tclose"] = -((t1[0] - t0[0]) * ux + (t1[1] - t0[1]) * uy)
        else:
            ep["vclose"] = ep["tclose"] = 0.0
        # the 10 s before: who opened the gap
        vb, tb = at(pos[who], s - 10), at(pos[tank], s - 10)
        ep["retreat"] = 0.0
        ep["gap_before"] = math.dist(vb[:2], tb[:2]) if vb and tb else -1
        if vb and tb:
            ep["v_before"] = math.dist(vb[:2], v0[:2])
            ep["t_before"] = math.dist(tb[:2], t0[:2])
        main = ep["mobs"].most_common(1)[0][0]
        ep["main"] = main
        eng = ep["eng"].get(main)
        if eng and eng[1] == tank:
            ep["origin"] = "switch"
        elif eng:
            ep["origin"] = "first:fight" if eng[2] else "first:idle"
        else:
            ep["origin"] = "unknown"
        ep["eng_dt"] = s - eng[0] if eng else -1
        ep["pull"] = len({int(t) for t in pulls if s - 1 <= t <= e})
        ep["pull3"] = len({int(t) for t in pulls if s - 1 <= t <= s + 3})
        lh = max((t for t, _ in hor if t <= s), default=None)
        lr = max((t for t, _ in rds if t <= s), default=None)
        ep["hor_cd"] = max(0.0, CD - (s - lh)) if lh is not None else 0.0
        ep["rd_cd"] = max(0.0, CD - (s - lr)) if lr is not None else 0.0
        taunts = sorted([t for t, d in hor if s <= t <= e + 1 and d in ep["mobs"]] +
                        [t for t, d in rds if s <= t <= e + 1 and d == who])
        ep["taunts"] = len(taunts)
        ep["first_taunt"] = taunts[0] - s if taunts else -1
        ep["rd_other"] = len([t for t, d in rds if s <= t <= e + 1 and d != who])
        ep["tank_target"] = any(s - 1 <= t <= e and g in ep["mobs"] for t, g in select)
        mid = min(gaps, key=lambda g: abs(g[1] - ep["gapmed"]))
        if ep["gap0"] > 10 or ep["gapmed"] > 10:
            ep["los0"] = sight(map_id, gaps[0][3], gaps[0][2])
            ep["losmed"] = sight(map_id, mid[3], mid[2])
            ep["los_frac"] = sum(sight(map_id, g[3], g[2]) for g in gaps) / len(gaps)
        else:
            ep["los0"] = ep["losmed"] = None
            ep["los_frac"] = 1.0
        ep["eng_dist"] = float(eng[3]) if eng else -1.0
        ep["eng_spec"] = specs.get(eng[1], "tank" if eng and eng[1] == tank else "?")[:6] if eng else "?"
        dead = any(not alive for ts, alive in tank_alive if s - 1 <= ts <= e)
        vx, tx = ep.get("v_before", 0.0), ep.get("t_before", 0.0)
        grew = ep["gap0"] - ep["gap_before"] if ep["gap_before"] >= 0 else 0.0
        ep["opened"] = ("static" if grew < 5 else "tank" if tx >= 2 * vx else "victim" if vx >= 2 * tx else "both")
        win = [v for ts, v in tank_ic if s - 0.5 <= ts <= max(e, s + 3)]
        ep["tank_ic"] = sum(win) / len(win) if win else 1.0
        win = [v for ts, v in tank_eng if s - 0.5 <= ts <= max(e, s + 3)]
        ep["tank_eng0"] = sum(win) / len(win) if win else 1.0
        if ep["fixate"]:
            cat = "fixate"
        elif dead:
            cat = "tank-dead"
        elif ep["gapmed"] <= 10:
            cat = "near"
        elif ep["pull3"] >= 2:
            cat = "pull-lock"
        elif ep["tank_ic"] < 0.5 and not taunts:
            cat = "tank-idle"
        elif ep["gapmed"] > 30:
            cat = "range"
        elif ep["los_frac"] < 0.5:
            cat = "los"
        elif min(ep["hor_cd"], ep["rd_cd"]) > 3 and not taunts:
            cat = "cooldown"
        elif taunts and taunts[0] - s <= 3:
            cat = "answered"
        elif taunts:
            cat = "late"
        else:
            cat = "none"
        ep["cat"] = cat
        yield ep


def main():
    floor = int(sys.argv[sys.argv.index("--min-damage") + 1]) if "--min-damage" in sys.argv else 8000
    tsv = "--tsv" in sys.argv
    cols = ["cat", "origin", "spec", "along", "gap0", "gapmed", "gapend", "gap_before", "t_before", "v_before", "vmove",
            "vclose", "tmove", "tclose", "pull", "pull3", "los_frac", "hor_cd", "rd_cd", "taunts", "first_taunt",
            "rd_other", "tank_target", "eng_dt", "eng_dist", "eng_spec", "opened", "tank_ic", "tank_eng0", "hits", "damage"]
    if tsv:
        print("scenario", "lane", "t", "who", "entry", "died", *cols, sep="\t")
    per = collections.defaultdict(collections.Counter)
    for arg in (Path(a) for a in sys.argv[1:] if not a.startswith("--") and Path(a).is_dir()):
        for lane in sorted(arg.glob("realm*")) or [arg]:
            if not (lane / "events.tsv.gz").exists():
                continue
            name = json.loads((lane / "terminal.json").read_text())["scenario"].replace("heroic-", "").split("-run")[0]
            per[name]["runs"] += 1
            for ep in scan(lane, floor):
                per[name][ep["cat"]] += 1
                per[name]["died:" + ep["cat"]] += ep.get("died", False)
                if tsv:
                    fmt = lambda v: f"{v:.1f}" if isinstance(v, float) else str(v)
                    print(name, f"{lane.parent.name}/{lane.name}", f"{ep['start']:.1f}-{ep['end']:.1f}", ep["who"],
                          ep["entry"], "DIED" if ep.get("died") else "", *(fmt(ep.get(c, "")) for c in cols), sep="\t")
    cats = ["fixate", "tank-dead", "near", "pull-lock", "tank-idle", "range", "los", "cooldown", "answered", "late", "none"]
    print("\nscenario\truns\t" + "\t".join(cats) + "\tdeaths", file=sys.stderr if tsv else sys.stdout)
    total = collections.Counter()
    for name, c in sorted(per.items()):
        total.update(c)
        print(name, c["runs"], *(f"{c[k]}" + (f"({c['died:' + k]}d)" if c["died:" + k] else "") for k in cats),
              sum(v for k, v in c.items() if k.startswith("died:")), sep="\t", file=sys.stderr if tsv else sys.stdout)
    print("total", total["runs"], *(f"{total[k]}" + (f"({total['died:' + k]}d)" if total["died:" + k] else "") for k in cats),
          sum(v for k, v in total.items() if k.startswith("died:")), sep="\t", file=sys.stderr if tsv else sys.stdout)


if __name__ == "__main__":
    main()
