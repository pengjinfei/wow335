import gzip, glob, re, sys, os
ids = {'127608':'301','127560':'303','127609':'304','127404':'306','127429':'307','127439':'308','127607':'309','127606':'311','127403':'314'}
root = sys.argv[1]
for f in sorted(glob.glob(root + '/**/events.tsv.gz', recursive=True)):
    eng = []
    deaths = 0
    try:
        with gzip.open(f, 'rt', errors='replace') as fh:
            for line in fh:
                p = line.rstrip('\n').split('\t')
                if len(p) < 8: continue
                if p[1] == 'state' and p[7].startswith('creature_engage'):
                    m = re.search(r'spawn_id=(\d+)', p[7])
                    if m and m.group(1) in ids:
                        eng.append((int(p[0]) // 1000, ids[m.group(1)]))
    except Exception:
        continue
    if not eng: continue
    t0 = eng[0][0]
    # packs engaged within 40 s of first ghoul-area engage
    burst = ["%s@%d" % (pk, t - t0) for t, pk in eng]
    print(os.path.relpath(f, root).replace("/events.tsv.gz",""), "t0=%d" % t0, " ".join(burst))
