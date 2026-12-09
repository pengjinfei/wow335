import gzip, sys, re, math
def pos(s):
    m = re.search(r'pos[:=](-?[\d.]+),(-?[\d.]+),(-?[\d.]+)', s); return tuple(map(float, m.groups())) if m else None
for d in sys.argv[1:]:
    arthas, along, mem, lead = set(), [], {}, []
    s_eng = s_dead = None; spread = None
    rows = [l.rstrip('\n').split('\t') for l in gzip.open(d + '/events.tsv.gz', 'rt')]
    rows.sort(key=lambda r: int(r[0]))
    for r in rows:
        t, src, ent, det = int(r[0]), r[2], r[5], r[7]
        if ent == '26499' and det.startswith('unit:'): arthas.add(src)
        if det.startswith('route_progress:'):
            along.append((t, float(re.search(r'along=([\d.]+)', det).group(1)))); lead.append((t, pos(det)))
        if det.startswith('pos:'): mem[src] = (t, pos(det))
        if ent == '26530' and s_eng is None and (det.startswith('creature_engage') or ('combat=true' in det)):
            s_eng = t; sp = pos(det)
            lp = min(lead, key=lambda x: abs(x[0]-t))[1] if lead else sp
            tank = min(mem, key=lambda g: math.dist(mem[g][1][:2], lp[:2]))
            spread = max(math.dist(mem[g][1][:2], mem[tank][1][:2]) for g in mem)
        if ent == '26530' and s_dead is None and 'alive=false' in det: s_dead = t
    first = lambda a: next((t for t, v in along if v >= a), None)
    a, b = first(816), first(1289)
    term = open(d + '/terminal.tsv').read().split('\t')
    print(d.split('/')[-1], 'res', term[3:5], 'arthas_deaths', len(arthas)-1, 'fire_st_s', (b-a)//1000 if a and b else None,
          'salramm_spread_yd', round(spread) if spread else None, 'salramm_s', (s_dead-s_eng)//1000 if s_eng and s_dead else None)
