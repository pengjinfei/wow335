# 矿坑泰兰努斯冰面（69628）：每场首领停在冰面旁的时间、各职业冰面伤害（被砸/自己走进）、坦克移动、战斗时长。用法 python3 ice.py <批次通配> [...]
import gzip,glob,re,sys,collections,math
from multiprocessing import Pool
K={'48666':'贼','49238':'萨','60043':'萨','42833':'法','53007':'牧','48066':'牧','48827':'坦','48952':'坦'}
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(r):
    if 'heroic-pos' not in open(r+'/request.json').read(): return None
    cl={};P=collections.defaultdict(dict);A=collections.defaultdict(list);B={};V={};H=[];X=[];W=collections.Counter()
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])//1000
        if c[1]=='spell' and c[4] in K and len(c[2])==4: cl[c[2]]=K[c[4]]
        if c[7].startswith('pos:') and len(c[2])==4: P[c[2]][t]=tuple(map(float,c[7][4:].split(',')[:2]))
        elif c[7].startswith('aoe:') and c[4]=='69628': m=re.search(r'pos=([-\d.]+),([-\d.]+)',c[7]); A[t].append((float(m[1]),float(m[2])))
        elif c[5]=='36658' and c[7].startswith('unit:pos') and len(c[3])==4: B[t]=tuple(map(float,c[7][9:].split(',')[:2]))
        elif c[1]=='damage' and len(c[3])==4 and c[6].isdigit():
            if c[4]=='69628': H.append((t,c[3],int(c[6])))
            elif c[5]=='36661' and c[4]!='69645': X.append((t,c[3]))
            elif c[5]=='36841': W['战士伤k']+=int(c[6])/1000
    tk=next((g for g,k in cl.items() if k=='坦'),None); o=collections.Counter(场=1)
    ts=[t for t in B if A.get(t)]; o['首领秒']=len(B)
    for t in ts:
        d=min(math.dist(B[t],p) for p in A[t]); o['首领<8.5']+=d<8.5; o['首领<11.5']+=d<11.5
        if P[tk].get(t) and P[tk].get(t-1): o['坦走']+=math.dist(P[tk][t],P[tk][t-1])
    last={}
    for t,g,x in sorted(H):
        if t-last.get(g,(-9,0))[0]>2: k='砸' if any(a==g and t-3<=s<=t for s,a in X) else '走'
        else: k=last[g][1]
        last[g]=(t,k); o[k+'伤k']+=x/1000; o['冰伤k'+cl.get(g,'?')]+=x/1000
    o.update(W); return r.split('/')[-2]+'/'+r[-1],o
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(D+g+'/realm*')) if glob.glob(r+'/events.tsv.gz')]
    with Pool(8) as p: Z=[z for z in p.map(one,rs) if z]
    n=len(Z); S=sum((z[1] for z in Z),collections.Counter()); print(n,'场，每场平均:')
    for k in('首领秒','首领<8.5','首领<11.5','走伤k','砸伤k','冰伤k贼','冰伤k牧','冰伤k法','冰伤k萨','冰伤k坦','战士伤k','坦走'): print(k,round(S[k]/n,1),'|',' '.join(str(round(z[1][k])) for z in Z))
