"""Tank (1141) path and nearest member to packs 202/204 in the 25 s before pack200 engage."""
import gzip,re,sys,math
P202=(1013.3,655.4);P204=(1003.8,678.3)
for d in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(d+'/events.tsv.gz','rt')]
    t200=min(int(r[0]) for r in rows if r[1]=='state' and 'spawn_id=12671' in r[7] and r[7].startswith('creature_engage') and re.search(r'spawn_id=12671[56]\b',r[7]))
    print(f'== {d} pack200 engage {t200/1000:.1f}s')
    for r in rows:
        t=int(r[0])
        if r[1]=='state' and r[7].startswith('pos:') and t200-25000<=t<=t200+2000 and t%5000<1000:
            x,y,z=map(float,r[7][4:].split(','))
            if r[2]=='1141' or True:
                pass
    # per second: tank pos, min member dist to 202/204
    by={}
    for r in rows:
        t=int(r[0])
        if r[1]=='state' and r[7].startswith('pos:') and t200-25000<=t<=t200+2000:
            x,y,z=map(float,r[7][4:].split(','));by.setdefault(t//1000,{})[r[2]]=(x,y)
    for s in sorted(by)[::3]:
        ps=by[s];tk=ps.get('1141')
        m2=min(math.dist(p,P202) for p in ps.values());m4=min(math.dist(p,P204) for p in ps.values())
        print(f'  {s:5d}s tank={tk[0]:.1f},{tk[1]:.1f}' if tk else f'  {s}s', f'min_to_202={m2:.1f} min_to_204={m4:.1f}')
