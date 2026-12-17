"""For every completed monster cast bar (>=1500 ms): which party interrupters could have stopped it.

For rogue (Kick 1766, 10 s), shaman (Wind Shear 57994, 6 s) and mage (Counterspell 2139, 24 s), at the moment the
cast completed: was the interrupt off cooldown for the last 500 ms of the cast, was the caster within reach
(kick 8 yd, shear 25 yd, counterspell 30 yd, 2D centre distance at the 1 s samples), and was that member "on" the
caster (dealt damage to it or cast on it during the bar or the 1.5 s before).

usage: who.py <data dir> > who.tsv
"""
import gzip, json, sys, bisect, math
from pathlib import Path
from collections import defaultdict
root = Path(sys.argv[1])
INT = {"rogue": ("1766", 10000, 8.0), "shaman": ("57994", 6000, 25.0), "mage": ("2139", 24000, 30.0)}
print("batch\trealm\tscenario\tgroup\tt\tentry\tspell\tsrc\tcast_ms\tvictim_tank\ttotal\tmaxhit\t" +
      "\t".join(f"{c}_ready\t{c}_range\t{c}_on" for c in INT) + "\ttank_on")
for lane in sorted(root.glob("*/realm*")):
    ev = lane / "events.tsv.gz"
    if not ev.exists():
        continue
    batch = lane.parent.name
    group = "base" if batch.startswith("r") else "fix"
    scen = json.load(open(lane / "terminal.json")).get("scenario", "?").replace("heroic-", "").split("-run")[0]
    spec = {}
    for f in (lane / "rosters").glob("*.tsv"):
        g = s = None
        for line in open(f):
            if line.startswith("guid\t"): g = line.strip().split("Low: ")[1]
            elif line.startswith("spec\t"): s = line.strip().split("\t")[1]
            if g and s: break
        spec[g] = s
    who = {c: next((g for g, s in spec.items() if s.startswith(c)), None) for c in INT}
    tank = next((g for g, s in spec.items() if s.startswith("paladin")), None)
    members = set(spec)
    done, dmg, uses = [], defaultdict(list), defaultdict(list)
    mpos, upos, touch, alive = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list)
    for line in gzip.open(ev, "rt", errors="replace"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8: continue
        t, kind, src, dst, spell, entry, amount, text = p
        t = int(t)
        if kind == "state":
            if text.startswith("pos:"):
                x, y, z = text[4:].split(",")[:3]; mpos[src].append((t, float(x), float(y)))
            elif text.startswith("unit:"):
                x, y, z = text.split("pos=")[1].split()[0].split(","); upos[src].append((t, float(x), float(y)))
            elif text.startswith("resource:"):
                alive[src].append((t, "alive=true" in text))
        elif kind == "spell":
            if entry != "0":
                if "cast_ms=" in text:
                    cm = int(text.split("cast_ms=")[1].split()[0])
                    if cm >= 1500: done.append((t, src, entry, spell, dst, cm))
            elif src in members:
                for c, (sid, cd, rng) in INT.items():
                    if spell == sid and src == who[c]: uses[c].append(t)
                if dst != "0": touch[(src, dst)].append(t)
        elif kind == "damage":
            if entry != "0" and spell != "0": dmg[(src, spell)].append((t, dst, int(amount)))
            elif entry == "0" and src in members and spell == "0": touch[(src, dst)].append(t)
    def at(lst, t):
        if not lst: return None
        i = bisect.bisect_right(lst, (t, 1e9, 1e9)) - 1
        return lst[max(i, 0)]
    def between(lst, a, b):
        i = bisect.bisect_left(lst, a); return i < len(lst) and lst[i] <= b
    bykey = defaultdict(list)
    for d in done: bykey[(d[1], d[3])].append(d)
    for (src, spell), lst in bykey.items():
        hits = dmg.get((src, spell), [])
        for i, (t, _, entry, _, dst, cm) in enumerate(lst):
            tnext = lst[i + 1][0] if i + 1 < len(lst) else 10 ** 12
            mine = [h for h in hits if t - 300 <= h[0] <= min(t + 4000, tnext - 301) and h[1] in members]
            total = sum(h[2] for h in mine); mx = max(mine, key=lambda h: h[2]) if mine else None
            victim = mx[1] if mx else dst
            cols = []
            up = at(upos.get(src), t)
            for c, (sid, cd, rng) in INT.items():
                g = who[c]
                last = [u for u in uses[c] if u <= t]
                ready = int(not last or last[-1] + cd <= t - 500)
                a = at(alive.get(g), t)
                if not g or (a and not a[1]): ready = -1
                mp = at(mpos.get(g), t)
                dist = math.hypot(mp[1] - up[1], mp[2] - up[2]) if mp and up else -1
                on = int(between(touch.get((g, src), []), t - cm - 1500, t + 300))
                cols += [ready, f"{dist:.0f}", on]
            ton = int(between(touch.get((tank, src), []), t - cm - 1500, t + 300))
            print("\t".join(map(str, [batch, lane.name, scen, group, t, entry, spell, src, cm, int(victim == tank), total,
                                      mx[2] if mx else 0] + cols + [ton])))
