"""Pack 273 (spawns 131872/131879/131888/131899) engaged within 60 s of pack 245 (131865/131881/131901): a chain pull."""
import gzip, re, sys
A = re.compile(r"spawn_id=(131865|131881|131901)\b"); B = re.compile(r"spawn_id=(131872|131879|131888|131899)\b")
n = c = 0
for d in sys.argv[1:]:
    a = b = None
    for line in gzip.open(f"{d}/events.tsv.gz", "rt"):
        if "creature_engage" not in line:
            continue
        t = int(line.split("\t", 1)[0]) // 1000
        if a is None and A.search(line): a = t
        if b is None and B.search(line): b = t
    if a is None: continue
    n += 1
    if b is not None and b - a < 60:
        c += 1; print(d, "chained", b - a)
print(f"{c}/{n} chained")
