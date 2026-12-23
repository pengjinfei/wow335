# 只取怪还在出生点、刚开战的那一拍：从出生点到当时坦克位置算一次，对照随后 2 秒内怪动没动
import sys,collections,math,hist,gzip,re,glob
from concurrent.futures import ProcessPoolExecutor
import dt
def job(d):
    try:
        if 'heroic-an' not in open(d+'/request.json').read(): return []
        m=dt.Mesh(601);M=dt.Q(m,*dt.MOB);B=dt.Q(m,*dt.BOT,{8:5.})
        P=collections.defaultdict(list);U=collections.defaultdict(list)
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            if c[7].startswith('pos:'): P[c[2]].append((int(c[0]),tuple(map(float,c[7][4:].split(',')))))
            elif c[5]=='29340' and c[7].startswith('unit:pos') and 'alive=true combat=true' in c[7]: U[c[2]].append((int(c[0]),tuple(map(float,re.match(r'unit:pos=(\S+)',c[7])[1].split(','))),c[3]))
        o=[]
        for k,S in U.items():
            t,p,v=S[0]
            if min(math.dist(p,h) for h in((536.90,491.37,289.6),(536.68,486.62,289.84)))>.8 or v not in P or len(S)<2: continue
            a=min(P[v],key=lambda x:abs(x[0]-t))[1]
            if math.dist(p,a)<6: continue
            mv=next((x[0]-t for x in S if math.dist(x[1],p)>.5),None);tm=next((x[0]-t for x in P[v] if x[0]>t and math.dist(x[1],a)>.3),None)
            o.append((d[-22:],k,t//1000,tuple(round(z,2) for z in a),'循环' if 'loop' in M.calc(p,a)['type'] else '可达','循环' if 'loop' in B.calc(a,p)['type'] else '可达','怪动于',mv,'坦克动于',tm,'持续',S[-1][0]-t))
        return o
    except Exception as e: return []
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e: R=[x for r in e.map(job,sys.argv[1:],chunksize=4) for x in r]
    C=collections.Counter()
    for x in R:
        first='怪先动/坦克没动' if x[7] is not None and (x[9] is None or x[7]<=x[9]) else '坦克先动' if x[9] is not None else '都没动'
        C['怪→坦克'+x[4],'坦克→怪'+x[5],first]+=1
    for k,v in C.items(): print(v,k)
    for x in R:
        if x[4]=='可达': print(x)
