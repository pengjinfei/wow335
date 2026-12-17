"""One pass over every run: (1) members standing in hostile ground circles (DynamicObject `aoe:` rows joined to the
same spell's damage rows), (2) cleave-type creature spells landing on members, with where the victim stood.

usage: scan.py <data root> <out dir>
Writes ground.tsv, cleave.tsv, melee_side.tsv
"""
import collections, gzip, json, math, sys
from pathlib import Path
import dbc

S = dbc.spells()
RAD = dbc.radius()
WEAPON = {17, 31, 58, 121}
CONE = {24, 54, 104, 60, 110}


def cleave_class(sp):
    kinds = set()
    for i in range(3):
        e = sp["effect"][i]
        weaponish = e in WEAPON or (e == 2 and sp["dmgclass"] == 2)
        if weaponish and sp["chain"][i] >= 2:
            kinds.add("chain")
        if weaponish and (sp["targetA"][i] in CONE or sp["targetB"][i] in CONE):
            kinds.add("cone")
    if "cleave" in sp["name"].lower() and not kinds:
        kinds.add("name")
    return "+".join(sorted(kinds))


CLEAVE = {str(i): c for i, sp in S.items() if (c := cleave_class(sp))}


def group_of(batch):
    return "base" if batch.startswith("r") else ("f1" if batch == "f1" else "fix")


def kv(text):
    out = {}
    for part in text.split(" "):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k] = v
    return out


def scan(lane, batch, ground, cleave, side):
    scen = json.loads((lane / "terminal.json").read_text()).get("scenario", "?").replace("heroic-", "").replace("-run-h5g", "").replace("-run-h219", "")
    rows = []
    members, tank = set(), None
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        p = line.rstrip("\n").split("\t", 7)
        if len(p) < 8:
            continue
        t, kind, src, dst, spell, entry, amount, text = p
        if text.startswith("resource:"):
            members.add(src)
        elif text.startswith("tank_state:") and tank is None:
            tank = src
        rows.append((int(t) / 1000, kind, src, dst, spell, entry, amount, text))
    roles = {}
    for f in sorted((lane / "rosters").glob("*.tsv")):
        g = s = None
        for l in f.read_text().splitlines():
            if l.startswith("guid\t"):
                g = l.split("Low: ")[1].strip()
            elif l.startswith("spec\t"):
                s = l.split("\t")[1]
        if g:
            roles[g] = s
    tag = (group_of(batch), batch, lane.name, scen)
    pos, upos, uvict = {}, {}, {}
    inst = {}                       # (src, spell, id) -> dict
    aoespells = set()
    for t, kind, src, dst, spell, entry, amount, text in rows:
        if text.startswith("aoe:") and src not in members:
            d = kv(text[4:])
            x, y, z = map(float, d["pos"].split(","))
            k = (src, spell, d["id"])
            if k not in inst:
                inst[k] = dict(t0=t, t1=t, x=x, y=y, z=z, r=float(d["r"]), entry=None, hits={})
            inst[k]["t1"] = t
            aoespells.add(spell)
    deaths = [(t, src) for t, kind, src, *_ in rows if kind == "death"]
    lastcleave = collections.defaultdict(list)   # member -> [(t, entry, spell, amount)]
    engaged = {}                                 # mob guid -> member it melees / targets (from unit: dst)
    for t, kind, src, dst, spell, entry, amount, text in rows:
        if text.startswith("pos:"):
            x, y, z = map(float, text[4:].split(","))
            pos[src] = (x, y, z, t)
        elif text.startswith("unit:"):
            d = kv(text[5:])
            x, y, z = map(float, d["pos"].split(","))
            upos[src] = (x, y, z, float(d.get("o", 0)), t, entry, d.get("combat") == "true" and d.get("alive") == "true")
            uvict[src] = dst
        elif kind == "damage" and dst in members and entry not in ("", "0") and int(amount or 0) > 0:
            if spell in aoespells and dst in pos:
                best = None
                px, py, pz, _ = pos[dst]
                for k, v in inst.items():
                    if k[1] != spell or not (v["t0"] - 1.6 <= t <= v["t1"] + 1.6):
                        continue
                    dd = math.dist((px, py, pz), (v["x"], v["y"], v["z"]))
                    if best is None or dd < best[0]:
                        best = (dd, k)
                if best:
                    v = inst[best[1]]
                    v["entry"] = entry
                    h = v["hits"].setdefault(dst, dict(n=0, dmg=0, t0=t, t1=t, d0=best[0], d1=best[0], dmax=best[0], p0=pos[dst][:3], p1=pos[dst][:3]))
                    h["n"] += 1; h["dmg"] += int(amount); h["t1"] = t; h["d1"] = best[0]; h["dmax"] = max(h["dmax"], best[0]); h["p1"] = pos[dst][:3]
            if spell in CLEAVE:
                # where the victim stood: mob position/orientation at the last sample, the mob's current victim
                m = upos.get(src)
                vic = uvict.get(src)
                ang = dmob = dvic = float("nan")
                if m and dst in pos:
                    px, py = pos[dst][0], pos[dst][1]
                    dmob = math.hypot(px - m[0], py - m[1])
                    a = math.atan2(py - m[1], px - m[0]) - m[3]
                    ang = abs((a + math.pi) % (2 * math.pi) - math.pi) * 180 / math.pi
                    if vic in pos:
                        dvic = math.hypot(px - pos[vic][0], py - pos[vic][1])
                cleave.append(tag + (f"{t:.1f}", entry, spell, S[int(spell)]["name"], CLEAVE[spell], dst, roles.get(dst, "?"),
                                     "tank" if dst == tank else "nontank", amount, f"{ang:.0f}", f"{dmob:.1f}", f"{dvic:.1f}",
                                     "primary" if vic == dst else "splash"))
                lastcleave[dst].append((t, entry, spell, int(amount)))
        # melee side sampling: once per unit: row of a mob in combat, where does each melee non-tank attacking nearby stand
        if text.startswith("unit:") and upos[src][6] and dst in members:
            m = upos[src]
            for who in members:
                if who == tank or who not in pos or t - pos[who][3] > 1.5 or roles.get(who, "").split("_")[0] not in ("rogue",):
                    continue
                px, py = pos[who][0], pos[who][1]
                dm = math.hypot(px - m[0], py - m[1])
                if dm > 6:
                    continue
                a = math.atan2(py - m[1], px - m[0]) - m[3]
                ang = abs((a + math.pi) % (2 * math.pi) - math.pi) * 180 / math.pi
                side[(tag[0], scen, entry, "front" if ang < 90 else "back")] += 1
    for (src, spell, iid), v in inst.items():
        for who, h in v["hits"].items():
            died = any(dt - 0.2 <= h["t1"] <= dt + 0.2 and dw == who for dt, dw in deaths)
            moved = math.dist(h["p0"], h["p1"])
            ground.append(tag + (f"{h['t0']:.1f}", v["entry"] or "?", spell, S[int(spell)]["name"] if int(spell) in S else "?", f"{v['r']:.1f}", who,
                                 roles.get(who, "?"), "tank" if who == tank else "nontank", str(h["n"]), str(h["dmg"]),
                                 f"{h['d0']:.1f}", f"{h['d1']:.1f}", f"{h['dmax']:.1f}", f"{moved:.1f}", f"{v['t1'] - v['t0'] + 1:.0f}", "died" if died else ""))
    # cleave deaths: cleave hits within 10 s before a member's death
    for dt, dw in deaths:
        hits = [(t, e, s, a) for t, e, s, a in lastcleave.get(dw, []) if dt - 10 <= t <= dt + 0.2]
        if hits:
            cleave.append(tag + (f"{dt:.1f}", hits[-1][1], hits[-1][2], S[int(hits[-1][2])]["name"], "DEATH", dw, roles.get(dw, "?"),
                                 "tank" if dw == tank else "nontank", str(sum(h[3] for h in hits)), str(len(hits)), "", "",
                                 "last-blow" if dt - hits[-1][0] <= 0.2 else "within10s"))
    return tag


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2])
    ground, cleave, side = [], [], collections.Counter()
    runs = []
    for b in sorted(p for p in root.iterdir() if p.is_dir() and p.name[0] in "rfv" and p.name[1:].isdigit()):
        for lane in sorted(b.glob("realm*")):
            runs.append(scan(lane, b.name, ground, cleave, side))
            print(b.name, lane.name, runs[-1][3], file=sys.stderr)
    (out / "runs.tsv").write_text("\n".join("\t".join(r) for r in runs) + "\n")
    (out / "ground.tsv").write_text("group\tbatch\trealm\tscen\tt\tentry\tspell\tname\tr\twho\tspec\trole\tticks\tdmg\td_first\td_last\td_max\tmoved\taoe_s\tdied\n" + "\n".join("\t".join(r) for r in ground) + "\n")
    (out / "cleave.tsv").write_text("group\tbatch\trealm\tscen\tt\tentry\tspell\tname\tclass\twho\tspec\trole\tamount\tangle\td_mob\td_victim\tkind\n" + "\n".join("\t".join(r) for r in cleave) + "\n")
    (out / "melee_side.tsv").write_text("\n".join("\t".join(k) + "\t" + str(v) for k, v in sorted(side.items())) + "\n")


main()
