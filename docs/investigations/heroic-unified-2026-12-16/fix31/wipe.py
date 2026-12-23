# 每人每 2 秒血量/死亡/承伤来源：wipe.py dir start end
import sys,gzip,re,glob,collections
d,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);g={}
for r in glob.glob(d+'/rosters/*slot-*.tsv'):
    kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
H={};D=collections.defaultdict(collections.Counter);out=collections.defaultdict(collections.Counter);E=[]
for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
    c=l.rstrip('\n').split('\t')
    if len(c)<8 or not c[0].isdigit(): continue
    t=int(c[0])/1000
    if not a<=t<=b: continue
    k=int(t//3*3)
    if c[1]=='damage' and c[3] in g: D[k][(g[c[3]],c[5],c[4])]+=int(float(c[6]))
    if c[1]=='heal' and c[3] in g: out[k][g[c[3]]]+=int(float(c[6]))
    if c[1]=='state' and c[2] in g:
        m=re.match(r'resource:hp=(\d+)/(\d+)',c[7])
        if m: H.setdefault(k,{})[g[c[2]]]=round(100*int(m[1])/int(m[2]))
    if 'death' in c[1] or 'dead' in c[7][:12] or 'encounter' in c[1]: E.append((k,round(t,1),c[1:8]))
for k in sorted(set(H)|set(D)):
    print(k,H.get(k,{}),[(*x,v) for x,v in D[k].most_common(4)])
    for e in E:
        if e[0]==k: print('     ',e[1],[str(x)[:60] for x in e[2]])
