# 每次踩冰（同一人 69628 伤害，间隔 <=2 秒算一次）：职业、起止、跳数、伤害、进冰前 3 秒站位离冰心、进时离首领、首领离冰心、目的（走着 or 被砸）
import gzip,glob,re,sys,math,collections
K={'48666':'贼','49238':'萨','60043':'萨','42833':'法','53007':'牧','48066':'牧','48827':'坦','48952':'坦'}
def one(r):
    P=collections.defaultdict(dict);B={};A={};cl={};H=collections.defaultdict(list);act={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;d=c[7];s=int(t)
        if c[1]=='spell' and c[4] in K: cl.setdefault(c[2],K[c[4]])
        if d.startswith('pos:'): P[c[2]][s]=tuple(map(float,d[4:].split(',')[:2]))
        elif d.startswith('aoe:') and c[4] in('69628','69238'):
            m=re.search(r'id=(\d+) pos=([-\d.]+),([-\d.]+)',d); A.setdefault(m[1],[s,s,float(m[2]),float(m[3])])[1]=s
        elif d.startswith('unit:') and c[5]=='36658':
            m=re.search(r'pos=([-\d.]+),([-\d.]+)',d); B[s]=(float(m[1]),float(m[2]))
        if c[1]=='damage' and c[4] in('69628','69238') and len(c[3])>=4 : H[c[3]].append((t,int(float(c[6]))))
    out=[]
    for v,h in H.items():
        g=[]
        for x in h:
            if g and x[0]-g[-1][-1][0]<=2.5: g[-1].append(x)
            else: g.append([x])
        for e in g:
            t0=int(e[0][0]); q=P[v].get(t0) or P[v].get(t0-1)
            if not q: continue
            near=[(math.dist(q,(a[2],a[3])),i,a) for i,a in A.items() if a[0]-2<=t0<=a[1]+2]
            if not near: continue
            dd,i,a=min(near); p3=P[v].get(t0-3) or q; b=B.get(t0) or B.get(t0-1)
            out.append((cl.get(v,v),t0,len(e),sum(x[1] for x in e),'冰龄%d'%(t0-a[0]),'离冰心%.0f<-%.0f'%(dd,math.dist(p3,(a[2],a[3]))),'离首领%.0f'%(math.dist(q,b) if b else -1),'首领离冰%.0f'%(math.dist(b,(a[2],a[3])) if b else -1)))
    return sorted(out,key=lambda x:x[1])

from multiprocessing import Pool
def wrap(r): return r,one(r)
def walked(x): # 冰龄>=2 秒，且 3 秒前离冰心更远
    n,o=x[5][3:].split('<-'); return int(x[4][2:])>=2 and int(o)>int(n)
if __name__=='__main__':
    v='-v' in sys.argv; rs=[r for p in sys.argv[1:] if p!='-v' for r in sorted(glob.glob(p+'/realm*')) if glob.glob(r+'/events.tsv.gz') and 'heroic-pos' in open(r+'/request.json').read()]
    with Pool(8) as p: Z=p.map(wrap,rs)
    n=len(Z); C=collections.Counter(); N=collections.Counter()
    for r,o in Z:
        w=[x for x in o if walked(x)]
        for x in w: C[x[0]]+=x[3]/1000; N[x[0]]+=1
        C['脚下']+=sum(x[3] for x in o if not walked(x))/1000
        if v and w: print(r); [print('  ',*x) for x in w]
    print(n,'场；每场走进冰面 次',round(sum(N.values())/n,2),'伤害k',round(sum(C[k] for k in N)/n,1),{k:(N[k],round(C[k]/n,1)) for k in N},'落在脚下k',round(C['脚下']/n,1)); print('每场走进k',[round(sum(x[3] for x in o if walked(x))/1000) for r,o in Z])
