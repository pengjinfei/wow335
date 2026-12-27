# 每场：战斗中怪的目标是非坦的总秒数(怪*秒，血量>1万)、按职业；第一次目标就是非坦的怪数；非坦承伤；坦克最低血量；坦克和集火同目标见 focus.py
import glob,gzip,re,sys,collections,os
from multiprocessing import Pool
C=collections.Counter
CL={'48666':'贼','49238':'萨','60043':'萨','42833':'法','42859':'法','53007':'牧','48066':'牧'}
def one(r):
    d=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]; T=C();cl={};V=[];fst={};DM=C();mn=1.0
    H=collections.defaultdict(list)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            if c[4] in CL: cl[c[2]]=CL[c[4]]
        elif c[1]=='damage' and len(c[3])==4 and len(c[2])!=4 and c[6].isdigit(): DM[c[3]]+=int(c[6])
        elif c[7].startswith('unit:') and 'combat=true' in c[7] and len(c[3])==4:
            m=re.search(r'hp=(\d+)/(\d+)',c[7])
            if m and int(m[2])>10000 and int(m[1])>0: V.append((c[2],c[3])); fst.setdefault(c[2],c[3])
        elif c[7].startswith('resource:'):
            m=re.search(r'hp=(\d+)/(\d+)',c[7])
            if m and int(m[2]): H[c[2]].append(int(m[1])/int(m[2]))
    if not T: return None
    tk=T.most_common(1)[0][0]; o=C(); o['打非坦秒']=sum(v!=tk for _,v in V); o['首个目标非坦']=sum(v!=tk for v in fst.values())
    for _,v in V:
        if v!=tk: o['打'+cl.get(v,'?')]+=1
    o['非坦承伤k']=sum(x for g,x in DM.items() if g!=tk)/1000; o['坦承伤k']=DM[tk]/1000; h=sorted(H[tk]); o['坦血<30%秒']=sum(x<.3 for x in h); o['非坦血<30%秒']=sum(x<.3 for g,q in H.items() if g!=tk and len(g)==4 for x in q)
    return d,o
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    def run(a):
        rs=[r for g in a.split(',') for r in sorted(glob.glob(D+g+'/realm*')) if os.path.exists(r+'/events.tsv.gz')]
        with Pool(8) as p: Z=[z for z in p.map(one,rs) if z]
        N=C(d for d,_ in Z); A=collections.defaultdict(C)
        for d,o in Z: A[d].update(o)
        return N,A
    N,A=run(sys.argv[1]); M,B=run(sys.argv[2]); n=sum(N[d] for d in N if M[d]); print(n,'场',dict(N))
    for k in('打非坦秒','打贼','打萨','打法','打牧','首个目标非坦','非坦承伤k','坦承伤k','坦血<30%秒','非坦血<30%秒'):
        print(k,round(sum(B[d][k]/M[d]*N[d] for d in N if M[d])/n,1),'→',round(sum(A[d][k] for d in N if M[d])/n,1))
