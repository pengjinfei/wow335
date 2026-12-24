# 找出含某目标名的等待段在事件时间轴上的位置：盗贼断伤窗口 + 同期谁打谁、位置
import gzip,glob,re,sys,collections
r=sys.argv[1];ent=sys.argv[2];g={};
for f in glob.glob(r+'/rosters/*slot-*.tsv'):
    kv=dict(l.rstrip('\n').split('\t',1) for l in open(f) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0][:3]
P=collections.defaultdict(dict);U=collections.defaultdict(dict);DM=collections.defaultdict(lambda:collections.Counter());S=[];H=collections.defaultdict(collections.Counter);N={}
for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
    c=l.rstrip('\n').split('\t')
    if len(c)<8 or not c[0].isdigit(): continue
    t=int(c[0])//1000
    if c[2] in g and c[7].startswith('pos:'): P[t][g[c[2]]]=tuple(map(float,c[7][4:].split()[0].split(',')))
    elif c[7].startswith('unit:'):
        m=re.search(r'pos=(\S+) .*?hp=(\d+)/(\d+) alive=(\w+) combat=(\w+)',c[7])
        if m and m[4]=='true': U[t][c[2]]=(c[5],tuple(map(float,m[1].split(','))),int(100*int(m[2])/int(m[3])),m[5]=='true')
    elif c[1]=='damage' and c[2] in g: DM[t][g[c[2]]]+=int(c[6] or 0);H[t][(g[c[2]],c[3])]+=1
def d(a,b): return round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5)
# 盗贼 8 秒以上不出伤、同时该怪在战斗
run=[]
for t in range(max(P) if P else 0):
    f=[(k,u) for k,u in U.get(t,{}).items() if u[0]==ent and u[3]]
    if f and not DM[t]['rog']: run.append(t)
    else:
        if len(run)>=6: S.append((run[0],run[-1]))
        run=[]
print('盗贼停手段',S)
for a,b in [x for x in S if x[1]-x[0]>=8][:int(sys.argv[3])]:
    for t in range(a-3,b+4,2):
        print(t,{k:round(v,-2) for k,v in DM[t].items()},'贼离坦',d(P[t]['rog'],P[t]['pal']) if 'rog' in P[t] and 'pal' in P[t] else '','怪',[(u[0],u[2],'战' if u[3] else '闲','离坦%d贼%d'%(d(u[1],P[t]['pal']),d(u[1],P[t]['rog']))) for u in U[t].values() if 'pal' in P[t] and d(u[1],P[t]['pal'])<60][:9])
