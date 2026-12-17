"""Route items whose hold point lies farther from where the tank shoots than the pull comes back (PULL_BACK_MAX_DISTANCE
= 50 yd): the fight then happens where the tank stands, the group released from the hold that far behind.
shoot point = from= if given, else the pack position pulled back along the line to the hold by pull= (default 25).
usage: farholds.py <route file or '-' for stdin> ..."""
import math, re, sys
for path in sys.argv[1:]:
    text = sys.stdin.read() if path == "-" else open(path).read()
    for line in text.splitlines():
        p = line.split()
        if len(p) < 5 or p[0] not in ("pack", "boss", "summoned"):
            continue
        kv = dict(re.findall(r"(\w+)=([^\s]+)", line.split("#")[0]))
        if "hold" not in kv or kv.get("side") == "1":
            continue
        pos = tuple(map(float, p[2:5])); hold = tuple(map(float, kv["hold"].split(",")))
        fight = tuple(map(float, kv["fight"].split(","))) if "fight" in kv else None
        if "from" in kv:
            shoot = tuple(map(float, kv["from"].split(",")))
        else:
            d = math.dist(pos, hold); pull = float(kv.get("pull", 25))
            shoot = pos if d <= pull else tuple(pos[i] + (hold[i] - pos[i]) * pull / d for i in range(3))
        d_shoot = math.dist(shoot, hold); d_pack = math.dist(pos, hold)
        back = fight or hold
        flag = "FAR" if math.dist(shoot, back) > 50 else ("far-hold" if d_pack > 50 else "")
        if flag:
            print(f"{path.split('/')[-1][:22]:22s} {p[0]} {p[1]:>5s} hold->pack {d_pack:5.0f} hold->shoot {d_shoot:5.0f} "
                  f"shoot->{'fight' if fight else 'hold'} {math.dist(shoot, back):5.0f} stay={kv.get('stay','0')} {'repeat' if 'repeat' in kv else ''} {flag}")
