import sys,gzip,re,collections,math
def ang(a,b): return math.degrees(abs((a-b+math.pi)%(2*math.pi)-math.pi))
K=collections.Counter()
for d in open(sys.argv[1]):
    d=d.strip()
    try:
      if 'heroic-hos' not in open(d+'/request.json').read(): continue
      U=collections.defaultdict(list);P=collections.defaultdict(list)
      for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])
        if c[1]=='state' and c[7].startswith('pos:'): P[c[2]].append((t,)+tuple(map(float,c[7][4:].split(',')))[:2])
        elif c[5]=='27963' and c[7].startswith('unit:'):
            m=re.match(r'unit:pos=(\S+) o=(\S+)',c[7]);x,y,_=map(float,m[1].split(','));U[c[2]].append((t,x,y,float(m[2]),'casting=59152' in c[7],c[3]))
    except Exception: pass
    for u,L in U.items():
        for a,b in zip(L,L[1:]):
            if a[4] and b[4] and b[0]-a[0]<1500 and a[5]==b[5] and P[a[5]]:
                f=lambda s:min(P[s[5]],key=lambda q:abs(q[0]-s[0]))
                be=lambda s:math.atan2(f(s)[2]-s[2],f(s)[1]-s[1])
                if ang(be(a),be(b))>12: K['victim swung','turned' if ang(a[3],b[3])>5 else 'frozen']+=1
print(K)
