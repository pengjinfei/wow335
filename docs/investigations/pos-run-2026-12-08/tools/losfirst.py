import os, time, re
fifo = "/tmp/ac_world_fifo8"; log = "/tmp/wow335-worldserver-realm8.log"
hold = (845.0, 70.0)
pts = [(848.66, 67.72), (848.45, 65.25), (851.24, 68.06), (854.45, 65.34), (850.0, 70.0), (847.0, 72.0), (845.6, 67.4), (853.0, 52.0)]
pairs = [(hold[0], hold[1], 517.0, x, y, 515.5) for x, y in pts] + [(845.6, 67.4, 516.0, x, y, 515.5) for x, y in pts[:4]] + [(848.0, 68.0, 515.5, x, y, 515.5) for x, y in pts[:4]]
start = os.path.getsize(log)
fd = os.open(fifo, os.O_WRONLY)
for a in pairs:
    os.write(fd, ("raidtest los 658 %.1f %.1f %.1f %.1f %.1f %.1f\n" % a).encode()); time.sleep(0.8)
os.close(fd); time.sleep(4)
out = open(log, errors="ignore").read()[start:]
got = {}
for m in re.finditer(r"from=\(([-\d.]+),([-\d.]+),[-\d.]+\) to=\(([-\d.]+),([-\d.]+),[-\d.]+\).*?los=(\w+) vmap_floor_from=([-\d.]+) vmap_floor_to=([-\d.]+)", out):
    got[tuple(round(float(v),1) for v in m.groups()[:4])] = (m.group(5), m.group(6), m.group(7))
for a in pairs:
    print(a, got.get((round(a[0],1), round(a[1],1), round(a[3],1), round(a[4],1)), "?"))
