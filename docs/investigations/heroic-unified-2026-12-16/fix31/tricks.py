# 每次嫁祸：放时是否在战斗、离这场战斗开始多久、之后 6 秒盗贼伤害；对比平时每 6 秒伤害。每次被抢：战斗开始多久、本场战斗里有没有放过、上次窗口里有多少伤害打在这只怪上
import glob,gzip,sys,collections
from multiprocessing import Pool
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import over
C=collections.Counter
def one(r):
    T=C();R=C();tr=collections.defaultdict(set);cb=collections.defaultdict(set);D=collections.defaultdict(list)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            if c[4]=='48666': R[c[2]]+=1
            if c[4]=='57934': tr[c[2]].add(t)
        elif c[1]=='damage' and len(c[2])==4 and len(c[3])!=4 and c[6].isdigit(): D[c[2]].append((t,c[5],int(c[6])))
        if c[7].startswith('resource:') and 'in_combat=true' in c[7]: cb[c[2]].add(int(t))
    if not T or not R: return None
    g=R.most_common(1)[0][0]; S=cb[g]; q=[]
    for t in sorted(tr[g]):
        if not q or t-q[-1]>5: q.append(t)
    def st(t):
        k=int(t)
        if k not in S and k+1 not in S: return None
        k=k if k in S else k+1; e=k
        while k-1 in S or k-2 in S: k-=1
        return t-k
    A=[(st(t),sum(d for s,_,d in D[g] if t<=s<t+6)) for t in q]; tot=sum(d for *_,d in D[g]); L=[]
    for z in over.one(r) or []:
        if z[3]=='贼' and z[5]>=1:
            p=[t for t in q if t<=z[9]+.5]; s=st(z[9]) or 0; L.append((z[0],z[1],round(s),round(z[9]-p[-1]) if p else -1,bool(p) and z[9]-p[-1]<=s))
    return A,tot/max(len(S),1)*6,L,len(S)
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(D+g+'/realm*'))]
    with Pool(8) as p: Z=[z for z in p.map(one,rs) if z]
    A=[a for z in Z for a in z[0]]; n=len(Z); print(n,'场 每场实放',round(len(A)/n,1),'理论',round(sum(z[3] for z in Z)/n/30,1),'平时6秒伤害',round(sum(z[1] for z in Z)/n))
    for nm,f in(('脱战放',lambda s:s is None),('开打0-3秒',lambda s:s is not None and s<3),('3-8',lambda s:s is not None and 3<=s<8),('8-20',lambda s:s is not None and 8<=s<20),('20+',lambda s:s is not None and s>=20)):
        q=[d for s,d in A if f(s)]; print(nm,round(len(q)/n,1),'窗口伤害中位',sorted(q)[len(q)//2] if q else 0,'窗口几乎没伤害<2000',sum(d<2000 for d in q)*100//max(len(q),1),'%')
    print('被抢(副本,怪,开打秒,距嫁祸,本场战斗放过)'); print([x for z in Z for x in z[2]])
