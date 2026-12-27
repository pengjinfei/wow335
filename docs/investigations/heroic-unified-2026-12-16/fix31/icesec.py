import gzip,sys,re,math,collections
r,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);K={'48666':'贼','49238':'萨','60043':'萨','42833':'法','53007':'牧','48827':'坦','48952':'坦'};cl={};P=collections.defaultdict(dict);A={};B={};H=collections.Counter();SP=collections.defaultdict(list)
for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
    c=l.rstrip('\n').split('\t')
    if len(c)<8 or not c[0].isdigit(): continue
    t=int(c[0])//1000;d=c[7]
    if c[1]=='spell' and c[4] in K: cl[c[2]]=K[c[4]]
    if d.startswith('pos:'): P[c[2]][t]=tuple(map(float,d[4:].split(',')[:2]))
    elif d.startswith('aoe:') and c[4]=='69628':
        m=re.search(r'id=(\d+) pos=([-\d.]+),([-\d.]+)',d); A.setdefault(m[1],[t,t,float(m[2]),float(m[3])])[1]=t
    elif c[5]=='36658' and d.startswith('unit:'):
        m=re.search(r'pos=([-\d.]+),([-\d.]+).*casting=(\d+)',d); B[t]=(float(m[1]),float(m[2]),m[3])
    if c[1]=='damage' and c[4]=='69628': H[(t,c[3])]+=int(c[6])
    if c[1]=='spell' and a<=t<=b: SP[(t,c[2])].append(c[4])
k={v:g for g,v in cl.items()}; R=k['贼'];TK=k['坦']
for t in range(a,b+1):
    p,q,x=P[R].get(t),P[TK].get(t),B.get(t)
    if not(p and q and x): print(t,'缺'); continue
    ic=[(i,z) for i,z in A.items() if z[0]<=t<=z[1]]
    f=lambda u:' '.join('%s:%.1f'%(i,math.dist(u,z[2:])) for i,z in sorted(ic,key=lambda y:math.dist(u,y[1][2:]))[:2])
    print(t,'贼(%.0f,%.0f)'%p,'冰',f(p),'| 离首领%.1f'%math.dist(p,x[:2]),'| 首领(%.0f,%.0f)'%x[:2],f(x[:2]),x[2],'| 坦(%.0f,%.0f)'%q,f(q),'| 伤',H.get((t,R),''),SP.get((t,R),'')[:4])
