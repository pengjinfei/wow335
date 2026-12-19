#!/usr/bin/env python3
"""Item uses that stopped a move: UseItemAction::UseItem stops a moving bot and fails; the next tick the item is used.
Signature per bot: "A:<item action> - FAILED" in one tick and "A:<same> - OK" within the next two ticks.
Also: was a movement action (name with move/avoid/dodge/flee/away/spread/out of/off/back/kite/keep/follow/reach) OK in the 3 ticks before."""
import collections, glob, gzip, json, re, sys
ITEM = re.compile(r"potion|sapphire|emerald|ruby|citrine|agate|healthstone")
MOVE = re.compile(r"move|avoid|dodge|flee|away|spread|out of|off |back|kite|keep|reach|portal|run")
tot = collections.Counter(); per = collections.Counter(); mv = collections.Counter()
for batch in [a for a in sys.argv[1:] if not a.startswith("--")]:
    for lane in sorted(glob.glob(batch + "/realm*")):
        try: dung = json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1]
        except Exception: continue
        tot["runs"] += 1
        ticks = collections.defaultdict(lambda: collections.deque(maxlen=5))  # bot -> last ticks, each a list of (action,result)
        pend = {}; noted = set()
        for line in gzip.open(lane + "/Playerbots.txt.gz", "rt", errors="replace"):
            m = re.search(r"(\w+five) (--- AI Tick ---|A:([^-]+?) - (OK|FAILED))", line)
            if not m:
                # Not a stop: the item's own cooldown, or a cast or channel in progress, fails the use standing still too.
                busy = re.search(r"(?:not has cooldown|current channeled spell|is casting).*bot name: (\w+five)", line)
                if busy:
                    noted.add(busy[1])
                    for k in [k for k in pend if k[0] == busy[1] and pend[k][0] == 2]:  # failed earlier this same tick
                        del pend[k]; tot["failed on cooldown or while casting (not counted)"] += 1
                continue
            bot = m[1]
            if m[2].startswith("---"):
                ticks[bot].append([]); noted.discard(bot)
                for k in [k for k in pend if k[0] == bot]:
                    pend[k][0] -= 1
                    if pend[k][0] < 0: del pend[k]
                continue
            if not ticks[bot]: ticks[bot].append([])
            name, res = m[3], m[4]
            ticks[bot][-1].append((name, res))
            if ITEM.search(name):
                if res == "FAILED" and bot in noted:
                    tot["failed on cooldown or while casting (not counted)"] += 1
                elif res == "FAILED" and len(ticks[bot]) > 1 and (name, "FAILED") in ticks[bot][-2]:
                    pend.pop((bot, name), None)  # failing tick after tick is not the stop: that fails once
                    tot["failed tick after tick (not counted)"] += 1
                elif res == "FAILED":
                    moved = [a for t in list(ticks[bot])[-4:] for a, r in t if r == "OK" and MOVE.search(a) and not ITEM.search(a)]
                    pend[bot, name] = [2, moved]
                elif (bot, name) in pend:
                    moved = pend.pop((bot, name))[1]
                    tot["stops"] += 1; per[dung] += 1
                    tot["stops after a move action"] += bool(moved)
                    for a in set(moved): mv[a] += 1
                    tot["item " + name] += 1
                    if "--list" in sys.argv: print(lane.split("/")[-2] + "/" + lane.split("/")[-1], bot, name, list(ticks[bot])[-4:])
print("TOTAL " + " | ".join(f"{k}={v}" for k, v in sorted(tot.items())))
print("per dungeon", dict(per)); print("moves cut", mv.most_common(25))
