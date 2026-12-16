"""Count in-combat Oculus dismounts using rider aura 53797 and the first/last live Eregos samples."""
import gzip
from pathlib import Path
import re
import sys

def scan(folder):
    mounts, losses, boss, touches, shifts = {}, [], [], [], []
    for raw in gzip.open(folder / "events.tsv.gz", "rb"):
        if b"\t27656\t578\tunit:" not in raw and b"\taura:" not in raw:
            continue
        t, _, src, dst, spell, entry, _, detail = raw.decode().strip().split("\t", 7)
        t = int(t)
        if entry == "27656" and "alive=true combat=true" in detail:
            boss.append((t, src, dst, detail))
        if not boss and spell in ("49427", "49459", "49463") and detail.startswith("aura:on"):
            mounts[src] = (dst, spell)
        if boss and spell == "53797" and detail.startswith("aura:off"):
            losses.append((t, src))
        if spell == "50341" and detail.startswith("aura:on"):
            touches.append((t, src, dst))
        if spell == "51162" and detail.startswith("aura:on"):
            shifts.append(t)
    if not boss:
        return
    start, bid, target, _ = boss[0]
    end = boss[-1][0]
    lost = [(t, p) for t,p in losses if start < t <= end]
    result = re.search(r"\t(kill|wipe|abort\w*|timeout)\t", (folder/"terminal.tsv").read_text())
    when, player = lost[0] if lost else (end, "-")
    uid, kind = mounts.get(player, ("-", "-"))
    g = [t for t in shifts if start <= t < when]
    after = g[0]+18000 if g else start
    casts = [(t,p) for t,b,p in touches if b == bid and after <= t <= min(after+15000,when)]
    tank = [row[2] for row in boss if after <= row[0] <= min(when,after+15000)]
    repeated = sum(p==target for t,p in casts)
    print(*[folder.parent.parent.name,folder.parent.name,folder.name,result[1] if result else "?",start,end,len(lost),when if lost else "-",player,uid,kind,target,len(g),when-after,tank.count(target),len(tank),repeated,",".join(f"{t-after}/{p}" for t,p in casts) or "-"],sep="\t")

print("group batch realm result start last lost first rider drake type pull shifts since_ms focused samples touches sequence".replace(" ","\t"))
for name in sys.argv[1:]:
    for p in sorted(Path(name).rglob("realm*/events.tsv.gz")):
        scan(p.parent)
