# 每次 59152/53167 起手（unit casting 从非到是，时刻用 left 或首样本）：锥内且当时在读条的非坦非治疗，读条是否在 1.1 秒内消失而没有对应 spell 完成
import sys,gzip,re,glob,collections,math
def job(d):
    g={};P={};cast={};U={};n=C=0;R=collections.Counter();start=None;comp=collections.defaultdict(list);E=[]
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    S=collections.defaultdict(list)
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])
        if c[2] in g and c[7].startswith('pos:'): P[c[2]]=tuple(map(float,c[7][4:].split(',')))
        if c[2] in g and c[7].startswith('resource:'):
            m=re.search(r'casting=(\d+) left_ms=(\d+)',c[7]);S[c[2]].append((t,m[1],int(m[2])))
        if c[1]=='spell' and c[2] in g: comp[c[2]].append((t,c[4]))
        if c[7].startswith('unit:pos') and c[5]=='27963':
            m=re.match(r'unit:pos=(\S+) o=(\S+)',c[7]);k=re.search(r'casting=(\d+)',c[7]);new=k and k[1] in('59152','53167')
            if new and not U.get(c[2]): E.append((t,tuple(map(float,m[1].split(','))),float(m[2]),dict(P)))
            U[c[2]]=new
    for t,p,o,pos in E:
        R['casts']+=1
        for w,q in pos.items():
            if g[w] in('paladin','priest'): continue
            dd=math.dist(p[:2],q[:2]);a=abs(math.remainder(math.atan2(q[1]-p[1],q[0]-p[0])-o,2*math.pi))
            if dd>30 or a>math.radians(28): continue
            R['in cone']+=1
            s=[x for x in S[w] if t-1500<x[0]<=t+100 and x[1]!='0' and x[2]>300]
            if not s: continue
            t0,sp,left=s[-1];R['in cone casting']+=1
            done=any(t0<=x<=t0+left+350 and y==sp for x,y in comp[w])
            R['cast completed' if done else 'cast gone']+=1
    return R
if __name__=='__main__':
    T=collections.Counter()
    ds=[l.strip() for l in open(sys.argv[1])]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(job,ds): T+=r
    print(sys.argv[1][-8:],len(ds),dict(T))
