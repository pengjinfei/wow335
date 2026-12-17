import gzip, sys
from pathlib import Path
for lane in map(Path, sys.argv[1:]):
    f = lane / "events.tsv.gz"
    if not f.exists(): continue
    t0 = fl = None; out = []
    for line in gzip.open(f, "rt"):
        t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
        t = int(t) / 1000
        if t0 is None and text.startswith("creature_engage:") and entry == "30278" and "along" not in text:
            t0, fl = t, src
        if t0 is None or t > t0 + 12: continue
        d = round(t - t0, 1)
        if src == fl and kind == "spell": out.append(f"+{d} cast {spell} {text.split()[0][:22]}")
        elif src == fl and text.startswith("cast_cancel"): out.append(f"+{d} CANCEL {spell} {text[12:60]}")
        elif (dst == fl or src == fl) and text.startswith("aura:on") and "harmful=true" in text and kind == "state": out.append(f"+{d} aura {spell}")
        elif src == fl and text.startswith("unit:") and "alive=false" in text and not any("dead" in o for o in out): out.append(f"+{d} dead")
        elif kind == "spell" and dst == fl and spell in ("1766", "57994", "2139", "10308", "48827", "31935", "853"): out.append(f"+{d} by{src}:{spell}")
    print(f"{lane.parent.name}/{lane.name}", " | ".join(out)[:330])
