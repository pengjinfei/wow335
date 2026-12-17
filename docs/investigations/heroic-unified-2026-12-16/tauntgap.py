"""Creatures left meleeing a non-tank: episodes of two or more melee swings on one non-tank member (swings at most 6 s
apart, any number of creatures), with what the paladin tank's taunts were doing.

Per episode: was the creature the tank's selected target during it (Righteous Defense on party skips the tank's current
target and leaves it to Hand of Reckoning), how long Hand of Reckoning 62124 still had on its 8 s cooldown at the
first swing, and whom Righteous Defense 31789 went to during the episode. "gapA" marks the shape of the Ahn'kahet
death in r1 realm6 at 182 s: the tank's own target on a member, Hand of Reckoning cooling down, no Righteous Defense on
that member.

usage: tauntgap.py <batch or realm dir>... [--min-damage N]
"""
import collections
import gzip
import json
from pathlib import Path
import sys

HOR, RD, HOR_CD, GAP = "62124", "31789", 8.0, 6.0
# Scripted fixates no taunt answers: Utgarde Pinnacle wolves 49026, Azjol-Nerub Skirmishers 52537.
FIXATE = {"49026", "52537"}


def scan(lane):
    tank, members, select, hor, rds, open_, done, fix = None, set(), [], [], [], {}, [], []
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
        t = int(t) / 1000
        if text.startswith("resource:"):
            members.add(src)
        elif text.startswith("tank_state:"):
            tank = tank or src
            select.append((t, dst))
        elif kind == "spell" and spell in FIXATE:
            fix.append((t, src, dst))
        elif kind == "spell" and src == tank and spell == HOR:
            hor.append(t)
        elif kind == "spell" and src == tank and spell == RD:
            rds.append((t, dst))
        elif kind == "damage" and spell == "0" and int(entry or 0) and dst in members and dst != tank and int(amount):
            ep = open_.get(dst)
            if ep and t - ep["end"] > GAP:
                done.append(open_.pop(dst))
                ep = None
            if not ep:
                ep = open_[dst] = dict(mobs=collections.Counter(), entry=entry, who=dst, start=t, end=t, hits=0, damage=0)
            ep["mobs"][src] += int(amount)
            ep.update(end=t, hits=ep["hits"] + 1, damage=ep["damage"] + int(amount))
        elif kind == "death" and src in open_:
            open_[src]["died"] = True
            done.append(open_.pop(src))
    for ep in done + list(open_.values()):
        if ep["hits"] < 2:
            continue
        # The tank's own target among them: Righteous Defense on party leaves that one to Hand of Reckoning.
        ep["tank_target"] = any(ep["start"] - 1 <= t <= ep["end"] and guid in ep["mobs"] for t, guid in select)
        last = max((t for t in hor if t <= ep["start"]), default=None)
        ep["hor_left"] = round(max(0.0, HOR_CD - (ep["start"] - last)), 1) if last is not None else 0.0
        ep["rd_to"] = [who for t, who in rds if ep["start"] <= t <= ep["end"] + 1]
        ep["fixate"] = any(ep["start"] - 12 <= t <= ep["end"] and
                           ((a in ep["mobs"] and b == ep["who"]) or (a == ep["who"] and b in ep["mobs"]))
                           for t, a, b in fix)  # the Skirmisher's Fixate is logged as cast by its victim
        ep["gapA"] = (ep["tank_target"] and ep["hor_left"] > 0 and ep["who"] not in ep["rd_to"] and not ep["fixate"])
        yield ep


def main():
    floor = int(sys.argv[sys.argv.index("--min-damage") + 1]) if "--min-damage" in sys.argv else 8000
    per = collections.defaultdict(lambda: collections.Counter())
    for arg in (Path(a) for a in sys.argv[1:] if Path(a).is_dir()):
        for lane in sorted(arg.glob("realm*")) or [arg]:
            if not (lane / "events.tsv.gz").exists():
                continue
            name = json.loads((lane / "terminal.json").read_text())["scenario"]
            per[name]["runs"] += 1
            for ep in scan(lane):
                if ep["damage"] < floor:
                    continue
                per[name]["episodes"] += 1
                per[name]["gapA"] += ep["gapA"]
                per[name]["fixate"] += ep["fixate"]
                per[name]["deaths"] += ep.get("died", False)
                print(name, f"{lane.parent.name}/{lane.name}", f"{ep['start']:.1f}-{ep['end']:.1f}", f"who={ep['who']}",
                      f"entry={ep['entry']}", f"mobs={len(ep['mobs'])}", f"hits={ep['hits']}", f"dmg={ep['damage']}",
                      f"tank_target={ep['tank_target']}", f"hor_left={ep['hor_left']}",
                      "rd_to=" + ",".join(ep["rd_to"]), "gapA" if ep["gapA"] else ("fixate" if ep["fixate"] else ""), "DIED" if ep.get("died") else "",
                      sep="\t")
    print()
    for name, c in sorted(per.items()):
        print(f"{name}\truns={c['runs']}\tepisodes={c['episodes']}\tfixate={c['fixate']}\tgapA={c['gapA']}\tdeaths={c['deaths']}")


if __name__ == "__main__":
    main()
