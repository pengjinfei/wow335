import gzip, math, sys
# Replay F12 v3 planning: Distract point k yd past the target (k in 4,6,8,9), current facings only, round-trip budget.
d, tgt = sys.argv[1], sys.argv[2]
R = 11.7
speed = 5.6
rows, rogue, best = {}, None, None
for line in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
    f = line.rstrip("\n").split("\t")
    if len(f) < 8 or f[1] != "state":
        continue
    t = int(f[0])
    if f[2] == "1053" and f[7].startswith("pos:"):
        x, y, z = map(float, f[7][4:].split(","))
        rogue = (t, x, y)
    elif f[7].startswith("unit:") and "combat=false" in f[7] and "hostile=true" in f[7] and "alive=true" in f[7]:
        kv = dict(p.split("=", 1) for p in f[7][5:].split(" ") if "=" in p)
        x, y, z = map(float, kv["pos"].split(","))
        rows[f[2]] = (t, x, y, float(kv["o"]))
        if f[2] == tgt and rogue and abs(rogue[0] - t) < 1500 and best is None:
            if 20 < math.hypot(rogue[1] - x, rogue[2] - y) < 23:
                best = (t, rogue, dict(rows))
if not best:
    sys.exit(d + " " + tgt + ": no moment")
t, rg, units = best
T = units[tgt]
foes = {k: v for k, v in units.items() if abs(v[0] - t) < 1500 and math.hypot(v[1] - T[1], v[2] - T[2]) < 40}
def faces(fx, fy, o, x, y):
    a = (math.atan2(y - fy, x - fx) - o) % (2 * math.pi)
    return a <= math.pi / 2 or a >= 3 * math.pi / 2
def hidden(x, y, view):
    for k, (ft, fx, fy, o) in view.items():
        dd = math.hypot(x - fx, y - fy)
        if dd <= 2.0 or (dd < R + 2 and faces(fx, fy, o, x, y)):
            return False
    return True
def path_ok(view, x, y):
    n = max(1, math.ceil(math.hypot(x - rg[1], y - rg[2]) / 1.5))
    return all(hidden(rg[1] + (x - rg[1]) * i / n, rg[2] + (y - rg[2]) * i / n, view) for i in range(1, n + 1))
dx0, dy0 = T[1] - rg[1], T[2] - rg[2]
L0 = math.hypot(dx0, dy0)
for stage in (22, 19, 16):
  rg = (rg[0], T[1] - dx0 / L0 * stage, T[2] - dy0 / L0 * stage)
  dx, dy = T[1] - rg[1], T[2] - rg[2]
  L = math.hypot(dx, dy)
  res = ["stage%d hidden=%s" % (stage, hidden(rg[1], rg[2], foes))]
  for k in (4, 6, 8, 9):
      px, py = T[1] + dx / L * k, T[2] + dy / L * k
      if math.hypot(px - rg[1], py - rg[2]) > 29:
          res.append((k, "out of range"))
          continue
      view = {}
      for key, (ft, fx, fy, o) in foes.items():
          if math.hypot(px - fx, py - fy) <= 9.5:
              o = math.atan2(py - fy, px - fx)
          view[key] = (ft, fx, fy, o)
      tf = math.atan2(py - T[2], px - T[1])
      ok = None
      for turn in (0, 0.5, -0.5, 1.0, -1.0):
          a = tf + math.pi + turn
          x, y = T[1] + 3.0 * math.cos(a), T[2] + 3.0 * math.sin(a)
          dist = math.hypot(x - rg[1], y - rg[2])
          why = ("spot" if not hidden(x, y, view) else "path" if not path_ok(view, x, y) else "time" if 2 * dist / speed + 1.5 > 10 else None)
          if why is None:
              ok = (turn, round(dist, 1))
              break
          ok = ok or why
      res.append((k, ok))
  print(d, tgt, "foes", len(foes), res)
