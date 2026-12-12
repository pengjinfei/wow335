import gzip,sys,collections
# boxes from g13 gravity log clusters (x0,x1,y0,y1,zmax)
BOX={'A_pool':(1625,1700,635,675,124),'B_chan':(1715,1810,720,770,111),'C':(1615,1655,885,930,108),'D':(1600,1690,805,870,124)}
NAMES={1116:'tank',1117:'priest',1118:'rogue',1119:'mage',1120:'shaman'}
for d in sys.argv[1:]:
    along=0; stage=''; segs=collections.defaultdict(list)
    for line in gzip.open(d+'/events.tsv.gz','rt'):
        f=line.rstrip('\n').split('\t')
        if len(f)<8 or f[1]!='state': continue
        t=int(f[0])/1000; src=int(f[2]); x=f[7]
        if x.startswith('route_progress:along='): along=int(x.split('=')[1].split()[0])
        elif x.startswith('team_stage:'): stage=x.split(':')[1].split()[0]
        elif x.startswith('pos:') and src in NAMES:
            px,py,pz=map(float,x[4:].split(','))
            for k,(x0,x1,y0,y1,zm) in BOX.items():
                if x0<=px<=x1 and y0<=py<=y1 and pz<zm:
                    segs[(k,src)].append((t,along,stage,pz))
    for (k,src),v in sorted(segs.items()):
        # split into episodes (gap>10s)
        ep=[[v[0]]]
        for s in v[1:]:
            (ep[-1].append(s) if s[0]-ep[-1][-1][0]<=10 else ep.append([s]))
        for e in ep:
            st=collections.Counter(s[2] for s in e).most_common(1)[0][0]
            print(f"{d:10} {k:7} {NAMES[src]:6} t={e[0][0]:6.0f}-{e[-1][0]:6.0f} ({e[-1][0]-e[0][0]:4.0f}s, n={len(e)}) along={e[0][1]}-{e[-1][1]} zmin={min(s[3] for s in e):.1f} stage={st}")
