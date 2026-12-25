import gzip,re,sys,collections,math
f=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3]);t0=None;bid=None
pos=collections.defaultdict(dict);U=collections.defaultdict(dict);dm=collections.defaultdict(collections.Counter);sp=collections.defaultdict(lambda:collections.defaultdict(list));wrap=collections.defaultdict(set);au=collections.defaultdict(lambda:collections.defaultdict(set));bs=collections.defaultdict(list);bh={}
for l in gzip.open(f,'rt',errors='replace'):
    c=l.rstrip('\n').split('\t')
    if len(c)<8 or not c[0].isdigit(): continue
    t=int(c[0])/1000;d=c[7]
    if t0 is None:
        if 'spawn_id=127042 ' in l and 'creature_engage' in l: t0=t;bid=c[2]
        else: continue
    s=int(t-t0)
    if s>b: break
    if d.startswith('pos:'): pos[c[2]][s]=tuple(map(float,d[4:].split(',')))
    elif d.startswith('unit:pos='):
        m=re.match(r'unit:pos=([-\d.,]+) o=\S+ hp=(\d+)/(\d+) alive=(\w+)',d)
        if m and c[2]==bid: pos[bid][s]=tuple(map(float,m[1].split(',')));bh[s]=round(100*int(m[2])/int(m[3]))
        if m and c[5]=='29742' and m[4]=='true': wrap[s].add((c[2],c[3]))
    if c[1]=='damage' and len(c[2])>=4: dm[c[2]][s]+=int(c[6] or 0)
    if c[1]=='damage' and c[4] in('55081','59842') : au['nova'][s].add(c[3])
    if c[1]=='spell' and len(c[2])>=4: sp[c[2]][s].append(c[4])
    if c[1]=='spell' and c[2]==bid: bs[s].append(c[4]+'>'+c[3])
P=sorted(p for p in pos if len(p)>=4)
for s in range(a,b+1):
    o=[]
    for p in P:
        x=pos[p].get(s);y=pos[bid].get(s) or pos[bid].get(s-1)
        o.append(f"{p[-1]}:{round(math.dist(x[:2],y[:2])) if x and y else '-':>2}码{dm[p][s]//100/10:>5}k")
    print(s,f"{bh.get(s)}%",' '.join(o),'| 缠',' '.join(f"{w}->{v}" for w,v in sorted(wrap[s])),'| 新星中',sorted(x[-1] for x in au['nova'][s]),'|首领',bs[s])
