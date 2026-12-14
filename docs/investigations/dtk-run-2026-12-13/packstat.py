import gzip, re, sys, glob, collections
route, *dirs = sys.argv[1:]
packs = {}  # spawn -> (item, haspull)
for line in open(route):
    if line.startswith("pack "):
        item = line.split()[1]
        m = re.search(r"spawns=([\d,]+)", line)
        if m:
            for s in m.group(1).split(","):
                packs[s] = (item, "pull=" in line)
stat = collections.defaultdict(lambda: [0, 0, 0, 0, set()])  # runs engaged, nontank first, deaths30, far-healer, haspull
for d in dirs:
    p = d + "/events.tsv.gz"
    try:
        f = gzip.open(p, "rt", errors="replace")
    except FileNotFoundError:
        continue
    first = {}
    deaths = []
    pos = {}
    try:
        for row in f:
            c = row.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            t = int(c[0])
            if c[1] == "death" and c[2] in ("1071", "1072", "1073", "1074", "1075"):
                deaths.append(t)
            elif c[1] == "state" and c[7].startswith("pos:") and c[2] in ("1071", "1072"):
                pos[c[2]] = tuple(map(float, c[7][4:].split(",")[:3]))
            elif c[1] == "state" and c[7].startswith("creature_engage"):
                m = re.search(r"spawn_id=(\d+) ", c[7])
                if not m or m.group(1) not in packs:
                    continue
                item, hp = packs[m.group(1)]
                if item in first:
                    continue
                v = re.search(r"victim=(\S+)", c[7]).group(1)
                far = 0
                if "1071" in pos and "1072" in pos:
                    a, b = pos["1071"], pos["1072"]
                    far = sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5
                first[item] = (t, v, hp, far)
    except EOFError:
        pass
    for item, (t, v, hp, far) in first.items():
        s = stat[item]
        s[0] += 1
        s[1] += v != "Txjokwanfive"
        s[2] += sum(1 for x in deaths if t <= x <= t + 30000)
        s[3] += far > 40
        s[4].add(hp)
rows = sorted(stat.items(), key=lambda kv: (-kv[1][2], -kv[1][1]))
print("item runs nontank_first deaths30 healer>40yd haspull")
for item, s in rows:
    if s[1] or s[2] or s[3]:
        print(item, s[0], s[1], s[2], s[3], "/".join(sorted(map(str, s[4]))))
