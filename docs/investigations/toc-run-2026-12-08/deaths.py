"""Each death in a batch: victim's class, killer entry, the last 10 s of damage taken by source entry and spell, the
victim's health/position track. Usage: python3 deaths.py <batch dir>"""
import gzip, sys, collections
from pathlib import Path
batch = Path(sys.argv[1])
for realm in sorted(batch.glob("realm*")):
    ev = realm / "events.tsv.gz"
    if not ev.exists():
        continue
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(ev, "rt")]
    roster = {}
    for f in (realm / "rosters").glob("*.tsv"):
        kv = dict(l.rstrip("\n").split("\t", 1) for l in f.open() if "\t" in l)
        roster[kv.get("guid", "?")] = f"{kv.get('class','?')}/{kv.get('role','?')}"
    entry = {}
    for r in rows:
        if r[1] in ("damage", "spell") and r[5] != "0":
            entry[r[2]] = r[5]
    for r in rows:
        if r[1] != "death":
            continue
        t, victim, killer = int(r[0]), r[2], r[3]
        print(f"== {realm.name} {t/1000:.0f}s victim={victim} {roster.get(victim,'?')} killer={killer} entry={entry.get(killer,'?')}")
        taken = collections.Counter()
        for d in rows:
            if d[1] == "damage" and d[3] == victim and t - 10000 <= int(d[0]) <= t:
                taken[(entry.get(d[2], d[2]), d[4])] += int(d[6] or 0)
        for (src, spell), amount in taken.most_common(6):
            print(f"   {amount:>7} from {src} spell {spell}")
