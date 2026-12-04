import sys,gzip,math
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
gap=[]; dist=[]
for f in sys.argv[2:]:
    fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
    if not fs: continue
    T0,T1=fs[0][0],fs[0][1]
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    td=next((int(r[0]) for r in rows if r[1]=='death' and r[2]=='1144' and T0<=int(r[0])<=T1+3000),None)
    if not td: continue
    prot={r[2] for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')}
    last={}; multi=None; pos={}
    for r in rows:
        t=int(r[0])
        if t>td: break
        if r[1]=='damage' and r[2] in prot and r[3] in ('1141','1142','1143','1144','1145'):
            last[r[2]]=(r[3],t)
            on=sum(1 for v,tt in last.values() if v=='1144' and t-tt<4000)
            if on>=2 and multi is None: multi=t
            if on<2: multi=None
        if r[1]=='state' and r[7].startswith('pos:') and r[2] in('1141','1144') and td-3000<=t: pos[r[2]]=tuple(map(float,r[7][4:].split(',')))
    gap.append((td-multi)/1000 if multi else None)
    if len(pos)==2: dist.append(round(math.dist(pos['1141'][:2],pos['1144'][:2]),1))
g=sorted(x for x in gap if x is not None); print('secs from >=2 protectors on mage to death',g,'none',gap.count(None))
print('tank-mage distance at death',sorted(dist))
