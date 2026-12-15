"""Per-run HoL counts for the PLAN: result, deaths (time, killer entry/spell), Arcing Burn hits, and the route along
at each Fire Elemental Totem cast (alongs that are not a boss hold mean the totem went down on trash).
Usage: count.py <batch dir | realm dir>..."""
import gzip
import sys
from pathlib import Path

BOSS = {"316", "330", "715", "1091", "1532"}  # route along of the bosses (316: the Bjarngrim hold)
SPARKS = {"28926", "31867"}  # Spark of Ionar, normal / heroic
dirs = [d for a in sys.argv[1:]
        for d in ([Path(a)] if (Path(a) / "events.tsv.gz").exists() else sorted(Path(a).glob("realm*")))]
tot = dict(runs=0, kills=0, deaths=0, arcing=0, fe_trash=0, fe_opens=0)
for d in dirs:
    term = (d / "terminal.tsv").read_text().split("\t") if (d / "terminal.tsv").exists() else []
    result = "kill" if "kill" in term else (term[3] if len(term) > 3 else "?")
    last, deaths, arcing, fe, along, opens = {}, [], 0, [], "?", 0
    with gzip.open(d / "events.tsv.gz", "rt") as f:
        for line in f:
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[1] == "state" and c[7].startswith("route_progress:along="):
                along = c[7].split("=")[1].split()[0]
            elif c[1] == "state" and "creature_engage:victim=Greater Fire Elemental" in c[7]:
                opens += 1  # a creature engaged by the elemental, not by a member
            elif c[1] == "damage":
                last[c[3]] = (c[5], c[4])
                arcing += c[5] in SPARKS
            elif c[1] == "death":
                entry, spell = last.get(c[2], ("?", "?"))
                deaths.append(f"{int(c[0]) / 1000:.0f}s guid{c[2]} along{along} by {entry}/{spell}")
            elif c[1] == "spell" and c[4] == "2894":
                fe.append(along)
    trash = sum(a not in BOSS for a in fe)
    tot["runs"] += 1
    tot["kills"] += result == "kill"
    tot["deaths"] += len(deaths)
    tot["arcing"] += arcing
    tot["fe_trash"] += trash
    tot["fe_opens"] += opens
    print(f"{d}\t{result}\tdeaths={len(deaths)} {deaths}\tarcing={arcing}\tfe_totem_alongs={fe} trash={trash} fe_opens={opens}")
print("TOTAL", tot)
