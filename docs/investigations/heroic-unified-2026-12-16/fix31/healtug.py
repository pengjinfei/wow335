# 治疗被两条走位规则来回拉：连续 ≥5 秒里“走近伤员”与另一条走位交替 ≥3 次，且没有读条治疗。用法 healtug.py <批次>...
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
R='reach party member to heal';MV=re.compile(r'\|A:([a-z0-9 \']*(?:avoid|move|away|step|behind|dodge|spread|formation|reach|flee|run|safe)[a-z0-9 \']*) - OK')
def j(r):
    try: d=re.search(r'heroic-(\w+)-run',open(r+'request.json').read())[1]
    except OSError: return []
    A=collections.OrderedDict();hp={};mx={};low={};dead={};H=None
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        t=int(f[0])
        if f[1]=='death': dead[t//1000]=f[2]
        if f[1]!='state': continue
        s=f[7]
        if s.startswith('heal_actions:'):
            H=f[2];A[t]=A.get(t,'')+s.split(':',2)[2]
        elif s.startswith('resource:'):
            m=re.search(r'hp=(\d+)/(\d+)',s)
            if m and 'alive=true' in s:
                q=int(m[1])/int(m[2]);k=t//1000
                if q<low.get(k,(9,))[0]: low[k]=(q,f[2])
    S=[(t//1000,[x for x in MV.findall('|'+a)]) for t,a in A.items()];o=[];run=[];
    def flush():
        if len(run)<4: return
        seq=[x for _,m in run for x in m];ch=sum(1 for a,b in zip(seq,seq[1:]) if (a==R)!=(b==R));dt=run[-1][0]-run[0][0]
        if ch>=3 and dt>=5:
            oth=collections.Counter(x for x in seq if x!=R).most_common(1)[0][0];ks=range(run[0][0],run[-1][0]+1)
            q=min((low[k] for k in ks if k in low),default=(1,''))
            o.append((d,'/'.join(r.split('/')[-3:-1]),run[0][0],dt,ch,oth,round(q[0]*100),[dead[k] for k in range(run[0][0],run[-1][0]+6) if k in dead]))
    for t,m in S:
        if m and (not run or t-run[-1][0]<=3): run.append((t,m))
        elif m: flush();run=[(t,m)]
    flush();return o
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(8) as p: o=[x for z in p.map(j,rs) for x in z]
    c=collections.defaultdict(list)
    for x in o:c[(x[0],x[5])].append(x)
    print(len(rs),'场',len(o),'段')
    for k,v in sorted(c.items(),key=lambda z:-len(z[1])): print(k,len(v),'段',sum(x[3] for x in v),'秒 死亡',sum(len(x[7]) for x in v),'最低血%',min(x[6] for x in v))
    for x in o:
        if x[7] or x[6]<25: print('  ',x)
