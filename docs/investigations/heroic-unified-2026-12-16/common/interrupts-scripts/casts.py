"""Monster cast bars (>=1500 ms) per run: completed, cancelled (and by what), damage landed on members.

usage: casts.py <data dir> [--pickle out.pkl]
Writes one row per completed or cancelled cast to a TSV on stdout:
batch realm scenario group t entry spell src kind(done|cancel) cast_ms remaining victim victim_is_tank total_dmg max_hit n_hit
  cancel_by(spell id of the member cast on it within 800 ms before, or 'death', or '-') victim_min_hp_pct_3s victim_died_3s
"""
import gzip, json, sys, bisect
from pathlib import Path
from collections import defaultdict

root = Path(sys.argv[1])
MINCAST = 1500
print("batch\trealm\tscenario\tgroup\tt\tentry\tspell\tsrc\tkind\tcast_ms\tremaining\tvictim\ttank\ttotal\tmaxhit\tnhit\tcancel_by\tminhp\tdied\tncasting")
for lane in sorted(root.glob("*/realm*")):
    ev = lane / "events.tsv.gz"
    if not ev.exists():
        continue
    batch = lane.parent.name
    group = "base" if batch.startswith("r") else ("f1" if batch == "f1" else "fix")
    scen = json.load(open(lane / "terminal.json")).get("scenario", "?")
    tank = None
    members = set()
    entry_of = {}
    done, cancels, dmg, mcasts, deaths = [], [], defaultdict(list), defaultdict(list), defaultdict(list)
    hp = defaultdict(list)
    casting = defaultdict(list)  # second -> list of (src) casting >=1500ms spells; filled later from unit rows
    unit_cast = []  # (t, src, spellid)
    for line in gzip.open(ev, "rt", errors="replace"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8:
            continue
        t, kind, src, dst, spell, entry, amount, text = p
        t = int(t)
        if kind == "state":
            if text.startswith("resource:"):
                members.add(src)
                a, b = text.split("hp=")[1].split()[0].split("/")
                hp[src].append((t, int(a), int(b)))
            elif text.startswith("tank_state:"):
                tank = tank or src
            elif text.startswith("unit:"):
                entry_of[src] = entry
                c = text.split("casting=")[1].split()[0]
                if c != "0":
                    unit_cast.append((t, src, c))
            elif text.startswith("cast_cancel:"):
                kv = dict(x.split("=") for x in text[len("cast_cancel:"):].split())
                cancels.append((t, src, spell, kv.get("by_self"), int(kv.get("cast_ms", 0)), int(kv.get("remaining_ms", 0)), dst))
            elif text.startswith("creature_engage:"):
                entry_of[src] = entry
        elif kind == "spell":
            if entry != "0":
                entry_of[src] = entry
                if "cast_ms=" in text:
                    cm = int(text.split("cast_ms=")[1].split()[0])
                    if cm >= MINCAST:
                        done.append((t, src, entry, spell, dst, cm))
            else:
                mcasts[dst].append((t, src, spell))
        elif kind == "damage":
            if entry != "0" and spell != "0":
                dmg[(src, spell)].append((t, dst, int(amount)))
        elif kind == "death":
            deaths[src].append(t)

    def after(victim, t0):
        lst = hp.get(victim)
        if not lst:
            return ""
        i = bisect.bisect_left(lst, (t0,))
        best = None
        while i < len(lst) and lst[i][0] <= t0 + 3000:
            pct = 100.0 * lst[i][1] / max(1, lst[i][2])
            best = pct if best is None else min(best, pct)
            i += 1
        return "" if best is None else f"{best:.1f}"

    def died(victim, t0):
        return int(any(t0 <= d <= t0 + 3000 for d in deaths.get(victim, ())))

    # completed casts
    bykey = defaultdict(list)
    for d in done:
        bykey[(d[1], d[3])].append(d)
    used = set()
    for (src, spell), lst in bykey.items():
        hits = dmg.get((src, spell), [])
        for i, (t, _, entry, _, dst, cm) in enumerate(lst):
            tnext = lst[i + 1][0] if i + 1 < len(lst) else 10 ** 12
            mine = [h for h in hits if t - 300 <= h[0] <= min(t + 4000, tnext - 301) and h[1] in members]
            total = sum(h[2] for h in mine)
            mx = max(mine, key=lambda h: h[2]) if mine else None
            victim = mx[1] if mx else dst
            print("\t".join(map(str, [batch, lane.name, scen, group, t, entry, spell, src, "done", cm, 0, victim,
                                      int(victim == tank), total, mx[2] if mx else 0, len(mine), "-",
                                      after(victim, mx[0]) if mx else "", died(victim, mx[0]) if mx else 0, 0])))
    for (t, src, spell, by_self, cm, rem, dst) in cancels:
        if src in members or cm < MINCAST:
            continue
        by = "-"
        if any(abs(t - d) <= 300 for d in deaths.get(src, ())):
            by = "death"
        else:
            cand = [m for m in mcasts.get(src, ()) if t - 800 <= m[0] <= t + 100]
            if cand:
                by = ",".join(sorted({m[2] for m in cand}))
        print("\t".join(map(str, [batch, lane.name, scen, group, t, entry_of.get(src, "?"), spell, src, "cancel", cm, rem,
                                  dst, int(dst == tank), 0, 0, 0, by if by_self != "true" else "self:" + by, "", 0, 0])))
