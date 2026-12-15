import gzip, sys, re, collections
L = [l.rstrip("\n") for l in gzip.open(sys.argv[1] + "/Playerbots.txt.gz", "rt")]
names = {"a": "T", "b": "P", "c": "R", "d": "M", "e": "S"}
st = max(i for i, l in enumerate(L) if "dungeon-run bot=" in l and "along=579" in l)
en = next(i for i in range(st, len(L)) if "dungeon-run bot=" in L[i] and "along=700" in L[i])
buf = []
def flush():
    if buf: print("    ", " ".join(buf)); buf.clear()
for i in range(st, en + 1):
    l = L[i]
    if "dungeon-run bot=" in l:
        flush(); print(i, l[:170].replace("dungeon-run bot=Txjokwanfive ", "LEAD "))
    else:
        m = re.match(r"Txjokw(\w)nfive A:(loot|move to loot|open loot|store loot|move to position|flee|follow|reach spell|return to pull position|stay) - OK", l)
        if m:
            tok = names[m[1]] + ":" + m[2].replace(" ", "_")
            if not buf or buf[-1] != tok: buf.append(tok)
flush()
