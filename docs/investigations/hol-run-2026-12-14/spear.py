"""Pack 1160 Vanguards (126937/126938): first engage victim (tank or not), spear (59178) damage on non-tanks, deaths.
usage: spear.py <batch>..."""
import gzip, glob, sys, re
for b in sys.argv[1:]:
    tot = dict(runs=0, nontank_first=0, spear_nt=0, spear_nt_runs=0, deaths=0)
    for d in sorted(glob.glob(b + "/realm*")):
        tot["runs"] += 1
        tank, first, sp, dead = None, None, 0, 0
        last_src = {}
        for line in gzip.open(d + "/events.tsv.gz", "rt"):
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[1] == "state":
                if tank is None and c[7].startswith("tank_state:"):
                    tank = c[2]
                elif first is None and "creature_engage:" in c[7] and re.search(r"spawn_id=12693[78]\b", c[7]):
                    first = c[3]
            elif c[1] == "damage":
                last_src[c[3]] = c[7]
                if c[4] == "59178" and c[3] != tank and re.search(r"spawn_id=12693[78]\b", c[7]):
                    sp += int(c[6] or 0)
            elif c[1] == "death" and re.search(r"spawn_id=12693[78]\b", last_src.get(c[2], "")):
                dead += 1
        tot["nontank_first"] += first is not None and first != tank
        tot["spear_nt"] += sp
        tot["spear_nt_runs"] += sp > 0
        tot["deaths"] += dead
    print(b, tot)
