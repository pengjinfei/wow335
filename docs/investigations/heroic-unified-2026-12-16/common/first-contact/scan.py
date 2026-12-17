"""First contact on a non-tank: every creature_engage chain whose first victim is a non-tank member, with what the
group was doing, and what followed.  Read-only over the archived runs.

A chain = creature_engage rows on group members, each at most 3 s after the one before.  One row per chain whose
FIRST engage is on a group member; on_tank=1 when that member is the tank (kept for the denominators).

Category (first that applies):
  (hit = a member's spell or damage row on a creature of the chain in the 2.5 s before: the member touched it first;
   otherwise the creature noticed the member - proximity, a call for help, or a script.)
  script     the creature is an encounter summon (spawn_id 0 / summoned by a creature), a route boss, or a route
             "summoned"/wave item: its first target is the script's choice, not proximity
  cc         the control chain's own contact: cc:cast = the victim cast polymorph / hex / sap / shackle in the 4 s
             before (the pack goes for the caster as it lands); cc:sneak = the victim was a stealthed rogue more than
             8 yd from the tank, group out of combat (seen, or unstealthed, on the way in)
  offroute   the creature is on no route item (ignored entries: event zombies, seed pods, non-elite walkers)
  fight      the group had been fighting for >= 5 s: a creature joining a fight under way
             (fight:hit = a member touched it first, fight:walker = it was walking in the 5 s before,
              fight:same = its route item already had a member engaged in this fight, fight:new = another item)
  pull       the leader's pull was under way (pull start / pull action OK / pull multiplier in its action list in the
             20 s before): pull:hit / pull:seen. Covered by member-attacked-away-from-tank.md, listed apart
  hit-first  group out of combat, no pull: a member touched the creature first
  patrol     the creature walked >= 2.5 yd in the 5 s before while out of combat (patrol:held = the tank had not
             moved 1.5 yd in the last 2 s, patrol:march = the tank was walking)
  edge       the creature stood and the tank was 19.0-21.5 yd (centres) from it: the leader's stop short of a pack
             (PULL_DISTANCE - PULL_APPROACH_MARGIN = 20 yd) is the aggro radius of a same-level creature, and a follower
             came to rest nearer (edge:cc = the leader ran "trash cc mark" in the 20 s before, edge:nocc)
  stop       the creature stood, the tank stood (< 1.5 yd in 2 s), elsewhere
  march      the creature stood, the tank was walking, and the victim was the member nearest the creature
             (nearest_member == victim_dist)
  other

Route items are read from the route files as they were at each batch's playerbots commit. Build ./routes once:
  for c in d7f8a020 5012bcc6 73464dd7; do mkdir -p routes/$c; git -C <mod-playerbots> archive $c data/dungeon-routes \
      | tar -x -C routes/$c --strip-components=2; done
(or point FC_ROUTES at such a directory).

usage: scan.py [batch ...] | gzip > clusters.tsv.gz      (also writes lanes.tsv next to itself)
"""
import os
import bisect
import collections
import glob
import gzip
import json
import math
import re
import sys
from pathlib import Path

D = Path("/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16")
ROUTES = Path(os.environ.get("FC_ROUTES", Path(__file__).parent / "routes"))
COMMIT = {"base": "d7f8a020", "fix": "5012bcc6", "fix3": "5012bcc6", "merged": "73464dd7"}
BATCHES = {"base": ["r%d" % i for i in range(1, 9)], "fix": ["f1", "f2", "f3"] + ["v%d" % i for i in range(1, 9)],
           "fix3": ["f4", "f5"], "merged": ["g1", "g2", "h1", "h2"]}
CC = {"118", "12824", "12825", "12826", "28271", "28272", "61305", "61721", "61780", "51514", "6770", "2070", "11297",
      "51724", "9484", "9485", "10955", "1725"}
STEALTH = "1784"
PULL_MARKS = ("A:pull start - OK", "A:pull action - OK", "Multiplier pull made action")
CHAIN_GAP, FIGHT_AGE = 3.0, 5.0


def routes(commit):
    """(map, spawn) -> (kind, along, flags, name)."""
    out = {}
    for f in (ROUTES / commit).glob("*.route"):
        m = int(f.name.split("-")[0])
        for line in open(f):
            body, _, name = line.partition("#")
            p = body.split()
            if not p or p[0] in ("node",) or len(p) < 2:
                continue
            kv = dict(x.split("=", 1) for x in p[2:] if "=" in x)
            flags = ",".join(k + ("=" + kv[k] if k in ("cc", "stay", "side", "pull") else "") for k in
                             ("hold", "from", "fight", "cc", "stay", "side", "pull", "clear", "repeat", "sent") if k in kv)
            for g in kv.get("spawns", "").split(","):
                if g:
                    out[(m, g)] = (p[0], p[1], flags, name.strip())
    return out


class Series:
    def __init__(self):
        self.t, self.v = [], []

    def add(self, t, v):
        self.t.append(t)
        self.v.append(v)

    def at(self, t):
        """Linear interpolation of an (x, y, z) series; None when empty."""
        if not self.t:
            return None
        i = bisect.bisect_right(self.t, t)
        if i == 0:
            return self.v[0]
        if i == len(self.t):
            return self.v[-1]
        t0, t1, a, b = self.t[i - 1], self.t[i], self.v[i - 1], self.v[i]
        if t1 - t0 > 2.5 or t1 == t0:
            return a
        f = (t - t0) / (t1 - t0)
        return tuple(a[k] + (b[k] - a[k]) * f for k in range(3))

    def last(self, t):
        i = bisect.bisect_right(self.t, t)
        return (self.t[i - 1], self.v[i - 1]) if i else (None, None)


def d2(a, b):
    return math.dist(a[:2], b[:2]) if a and b else float("nan")


def scan(lane, route):
    tank, map_id = None, 0
    pos = collections.defaultdict(Series)        # member -> positions
    hp = collections.defaultdict(Series)         # member -> hp pct
    cpos = collections.defaultdict(Series)       # creature -> ((x, y, z), combat, target)
    stage = Series()                             # (fighting, in_combat)
    along = Series()
    acts = []                                    # (t, text) tank action rows
    engages, cc_casts, deaths = [], [], []
    stealth = collections.defaultdict(Series)    # member -> on/off
    dmg_in = collections.defaultdict(list)       # member -> [(t, amount, creature)]
    tank_on = collections.defaultdict(list)      # creature -> [t] tank spell or damage on it
    rd = []                                      # (t, member) Righteous Defense
    hits = collections.defaultdict(list)         # creature -> [(t, member, spell)] member spell or damage on it
    specs = {}
    for f in sorted((lane / "rosters").glob("*.tsv")):
        row = dict(line.rstrip("\n").split("\t", 1) for line in open(f) if "\t" in line)
        specs[row["guid"].split("Low: ")[1].strip()] = row.get("spec", "?")
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8:
            continue
        t, kind, src, dst, spell, entry, amount, text = p
        t = int(t) / 1000
        if kind == "state":
            if text.startswith("pos:"):
                pos[src].add(t, tuple(map(float, text[4:].split(","))))
                map_id = int(amount)
            elif text.startswith("unit:"):
                m = re.match(r"unit:pos=([-\d.]+),([-\d.]+),([-\d.]+) .*?combat=(\w+)", text)
                if m:
                    cpos[src].add(t, ((float(m[1]), float(m[2]), float(m[3])), m[4] == "true", dst))
            elif text.startswith("resource:"):
                m = re.match(r"resource:hp=(\d+)/(\d+)", text)
                if m and int(m[2]):
                    hp[src].add(t, (100.0 * int(m[1]) / int(m[2]), 0, 0))
            elif text.startswith("tank_state:"):
                if tank is None:
                    tank = src
            elif text.startswith("team_stage:"):
                m = re.search(r"in_combat=(\d+)", text)
                stage.add(t, (text.startswith("team_stage:fighting"), int(m[1]) if m else 0, 0))
            elif text.startswith("route_progress:along="):
                along.add(t, (int(text[21:].split()[0]), 0, 0))
            elif text.startswith("tank_actions:"):
                acts.append((t, text))
            elif text.startswith("creature_engage:") and "victim_member=true" in text:
                m = re.search(r"victim_dist=([-\d.]+) pos=([-\d.]+),([-\d.]+),([-\d.]+) nearest_member=([-\d.]+) "
                              r"origin:spawn_id=(\d+) summoner=GUID Full: \S+ Type: (\w+)", text)
                if m and m[7] != "Player":
                    engages.append(dict(t=t, c=src, v=dst, entry=entry, vdist=float(m[1]),
                                        cpos=(float(m[2]), float(m[3]), float(m[4])), nearest=float(m[5]),
                                        spawn=m[6], summoned=m[7] != "None" or m[6] == "0"))
            elif text.startswith("aura:") and spell == STEALTH:
                stealth[src].add(t, (text.startswith("aura:on"), 0, 0))
        elif kind == "spell":
            if spell in CC and src in specs:
                cc_casts.append((t, src, spell, dst))
            if src == tank and tank:
                if spell == "31789":
                    rd.append((t, dst))
                elif dst != "0" and dst not in specs:
                    tank_on[dst].append(t)
            if src in specs and dst != "0" and dst not in specs:
                hits[dst].append((t, src, spell))
        elif kind == "damage":
            if entry not in ("0", "") and dst in specs:
                dmg_in[dst].append((t, int(amount or 0), src))
            else:
                if src == tank and tank:
                    tank_on[dst].append(t)
                if src in specs:
                    hits[dst].append((t, src, spell))
        elif kind == "death" and src in specs:
            deaths.append((t, src))
    if tank is None:
        return [], 0
    members = set(specs)
    # fights: contiguous team_stage "fighting" runs
    fight_start = []
    prev = False
    for t, v in zip(stage.t, stage.v):
        if v[0] and not prev:
            fight_start.append(t)
        prev = v[0]
    fight_end = []
    prev = False
    for t, v in zip(stage.t, stage.v):
        if prev and not v[0]:
            fight_end.append(t)
        prev = v[0]

    engages.sort(key=lambda e: e["t"])
    chains = []
    for e in engages:
        if chains and e["t"] - chains[-1][-1]["t"] <= CHAIN_GAP:
            chains[-1].append(e)
        else:
            chains.append([e])
    rows, opened_on_tank = [], 0
    item_seen = {}   # route item -> last engage time (for fight:same)
    for chain in chains:
        e = chain[0]
        t = e["t"]
        ritem = route.get((map_id, e["spawn"]))
        key = (ritem[0] + " " + ritem[1]) if ritem else "-"
        was_seen = item_seen.get(key)
        for x in chain:
            r2 = route.get((map_id, x["spawn"]))
            if r2:
                item_seen[r2[0] + " " + r2[1]] = x["t"]
        if e["v"] == tank:
            opened_on_tank += 1
        if e["v"] not in members:
            continue
        v = e["v"]
        st_t, st = stage.last(t - 0.05)
        fighting = bool(st and st[0])
        i = bisect.bisect_right(fight_start, t - 0.05)
        fight_age = t - fight_start[i - 1] if fighting and i else 0.0
        j = bisect.bisect_right(fight_end, t)
        since = t - fight_end[j - 1] if j and not fighting else -1.0
        tp, vp = pos[tank].at(t), pos[v].at(t)
        tp3, vp3 = pos[tank].at(t - 2), pos[v].at(t - 2)
        tank_moved, vic_moved = d2(tp, tp3), d2(vp, vp3)
        others_moved = max((d2(pos[m].at(t), pos[m].at(t - 2)) for m in members if pos[m].t), default=0.0)
        vic_nearest = abs(e["nearest"] - e["vdist"]) < 0.05
        # creature walking before the engage: any creature of the chain
        c_moved = 0.0
        for x in chain:
            s = cpos[x["c"]]
            k = bisect.bisect_left(s.t, t - 6.0)
            if k < len(s.t) and s.t[k] <= x["t"] - 0.3 and not s.v[k][1]:
                c_moved = max(c_moved, d2(s.v[k][0], x["cpos"]))
        d_tc, d_vc, d_vt = d2(tp, e["cpos"]), d2(vp, e["cpos"]), d2(vp, tp)
        recent = [text for ta, text in acts if t - 20 <= ta <= t]
        pull = any(mark in text for text in recent for mark in PULL_MARKS)
        ccmark = any("A:trash cc mark - OK" in text for text in recent)
        last_ok = "-"
        for ta, text in reversed(acts):
            if ta > t:
                continue
            if ta < t - 5:
                break
            m = re.findall(r"A:([a-z ]+) - OK", text)
            if m:
                last_ok = m[-1]
                break
        vic_cc = [s for tc, who, s, _ in cc_casts if who == v and t - 4 <= tc <= t + 0.3]
        s_t, s_on = stealth[v].last(t + 0.2)
        # who touched a creature of the chain first (a spell row is logged at the cast, its hit lands up to ~2 s on)
        prov = min(((th, who, sp) for x in chain for th, who, sp in hits[x["c"]] if t - 2.5 <= th <= t + 0.1),
                   default=None)
        provoker = "-" if not prov else "victim" if prov[1] == v else "tank" if prov[1] == tank else "member"
        # stealth dropped in the same instant still counts as "was stealthed"
        k = bisect.bisect_right(stealth[v].t, t - 0.3)
        was_stealthed = bool(k and stealth[v].v[k - 1][0])
        kind = ritem[0] if ritem else "-"
        if e["summoned"] or kind in ("boss", "summoned") or (ritem and ("repeat" in ritem[2] or "sent" in ritem[2])):
            cat = "script"
        elif not ritem:
            cat = "offroute"
        elif vic_cc or (was_stealthed and d_vt > 8 and not fighting):
            cat = "cc:" + ("cast" if any(c != "1725" for c in vic_cc) else "sneak")
        elif fighting and fight_age >= FIGHT_AGE:
            cat = "fight:" + ("hit" if prov else "walker" if c_moved >= 2.5 else
                              "same" if was_seen and t - was_seen < 60 else "new")
        elif pull:
            cat = "pull:" + ("hit" if prov else "seen")
        elif prov:
            cat = "hit-first"
        elif c_moved >= 2.5:
            cat = "patrol:held" if tank_moved < 1.5 else "patrol:march"
        elif 19.0 <= d_tc <= 21.5:
            cat = "edge:cc" if ccmark else "edge:nocc"
        elif tank_moved < 1.5:
            cat = "stop"
        elif vic_nearest:
            cat = "march"
        else:
            cat = "other"
        taken = sum(a for td, a, _ in dmg_in[v] if t <= td <= t + 10)
        hs = hp[v]
        lo = bisect.bisect_left(hs.t, t)
        hi = bisect.bisect_right(hs.t, t + 10)
        minhp = min((x[0] for x in hs.v[lo:hi]), default=100.0)
        died = any(who == v and t <= td <= t + 15 for td, who in deaths)
        deaths30 = sum(1 for td, who in deaths if t <= td <= t + 30)
        react = min((x - t for x in tank_on[e["c"]] if x >= t), default=None)
        react_any = min([x - t for c in {x["c"] for x in chain} for x in tank_on[c] if x >= t] +
                        [x - t for x, who in rd if x >= t and who == v], default=None)
        nvic = len({x["v"] for x in chain})
        rows.append(dict(
            lane=f"{lane.parent.name}/{lane.name}", map=map_id, t=round(t, 1), cat=cat, on_tank=int(v == tank),
            victim=specs.get(v, "?"),
            entry=e["entry"], spawn=e["spawn"], item=key, flags=ritem[2] if ritem else "",
            n=len(chain), n_nontank=sum(x["v"] != tank for x in chain), victims=nvic,
            vdist=e["vdist"], nearest=e["nearest"], vic_nearest=int(vic_nearest), d_vc=round(d_vc, 1), d_tc=round(d_tc, 1), d_vt=round(d_vt, 1),
            tank_moved=round(tank_moved, 1), vic_moved=round(vic_moved, 1), others_moved=round(others_moved, 1),
            c_moved=round(c_moved, 1), fighting=int(fighting), fight_age=round(fight_age, 1), since=round(since, 1),
            pull=int(pull), ccmark=int(ccmark), provoker=provoker, prov_spell=prov[2] if prov else "-", vic_cc="+".join(vic_cc) or "-", stealthed=int(was_stealthed),
            leader=last_ok.replace(" ", "_"), along=(along.last(t)[1] or (0,))[0],
            taken10=taken, minhp=round(minhp), below40=int(minhp < 40), died=int(died), deaths30=deaths30,
            react=round(react, 1) if react is not None and react <= 60 else -1,
            react_any=round(react_any, 1) if react_any is not None and react_any <= 60 else -1,
            name=(ritem[3] if ritem else "")))
    return rows, opened_on_tank


def main():
    route_at = {g: routes(c) for g, c in COMMIT.items()}
    want = sys.argv[1:] or [b for bs in BATCHES.values() for b in bs]
    group = {b: g for g, bs in BATCHES.items() for b in bs}
    first, meta = True, []
    for b in want:
        for lane in sorted((D / b).glob("realm*")):
            if not (lane / "events.tsv.gz").exists():
                continue
            term = json.loads((lane / "terminal.json").read_text())
            scen = term["scenario"].split("-")[1]
            rows, on_tank = scan(lane, route_at[group.get(b, "merged")])
            meta.append((group.get(b, "?"), b, lane.name, scen, on_tank, len(rows)))
            for r in rows:
                r = dict(group=group.get(b, "?"), dungeon=scen, **r)
                if first:
                    print(*r.keys(), sep="\t")
                    first = False
                print(*r.values(), sep="\t")
    with open(Path(__file__).with_name("lanes.tsv"), "w") as f:
        print("group", "batch", "realm", "dungeon", "chains_on_tank", "chains_on_nontank", sep="\t", file=f)
        for m in meta:
            print(*m, sep="\t", file=f)


if __name__ == "__main__":
    main()
