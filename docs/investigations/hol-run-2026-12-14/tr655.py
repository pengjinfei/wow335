"""trace excerpt: OK actions + dungeon-run lines from the last item=26 line before 655's engage to 'in combat progress=6xx'.
usage: tr655.py batch/realmN"""
import gzip, sys, re
L = [l.rstrip("\n") for l in gzip.open(sys.argv[1] + "/Playerbots.txt.gz", "rt")]
# find the first 'waiting: X in combat' after the item=26 group send
i26 = [i for i, l in enumerate(L) if "dungeon-run bot=" in l and "item=26" in l]
s = i26[0]
end = next((i for i in range(s, len(L)) if "dungeon-run bot=" in L[i] and ("item=27" in L[i] and "pull item=27" in L[i] or re.search(r"in combat progress=6[3-9]\d", L[i]))), s + 40000)
# start: last 'item=26' dungeon-run line before end
st = max(i for i in i26 if i < end)
st = max(s, st - 3000)
names = {"a": "T", "b": "P", "c": "R", "d": "M", "e": "S"}
for i in range(st, min(end + 1, len(L))):
    l = L[i]
    if "dungeon-run" in l or re.search(r"A:(loot|move to loot|open loot|store loot|follow|stay|reach melee|reach spell|move to|flee|set facing|return|check mount|combat formation move|go to|move out|stay position).* - OK", l):
        m = re.match(r"Txjokw(\w)nfive", l)
        print(i, (names.get(m[1]) if m else ""), l[:200])
