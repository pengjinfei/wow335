# 法庭：坦克身上 >=2 只护卫者时离开台阶脚 >8 码；当时目标是谁；之后 6 秒盗贼吃顺劈
import sys,gzip,re,glob,collections,math
from concurrent.futures import ProcessPoolExecutor
def job(d):
    try:
        if 'heroic-hos' not in open(d+'/request.json').read(): return
        g={}
        for r in glob.glob(d+'/rosters/*slot-*.tsv'):
            kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec']
        tk=next(k for k,v in g.items() if v.startswith('paladin'));rg=next((k for k,v in g.items() if v.startswith('rogue')),None)
        P={};on={};ent={};sec=0;near=[];ev=[];lk={};hits=[];anyp=0;tgt=0
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000;s=c[7]
            if c[2]==tk and s.startswith('pos:'):
                P=tuple(map(float,s[4:].split(',')))
                n=sum(1 for k,(tt,v,q) in on.items() if t-tt<1.6 and v==tk and math.dist(q,P[:2])<8)
                if n>=2: near.append((t,P,tgt))
            elif s.startswith('tank_state'): m=re.search(r'entry=(\d+)',s);tgt=int(m[1])
            elif s.startswith('unit:pos') and c[5]=='27983' and 'alive=true' in s:
                on[c[2]]=(t,c[3],tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+)',s).groups())))
            elif c[1]=='damage' and c[4]=='42724' and c[3]==rg and int(c[6])>0: hits.append((t,int(c[6])))
        return '/'.join(d.split('/')[-2:]),near,hits
    except Exception as x: return
if __name__=='__main__':
    ds=[d.rstrip('/') for d in glob.glob(sys.argv[1]+'/*/realm*/') if re.match(r'[lhw](full|pass|spot|pit)?(7[2-9]|80)',d.rstrip('/').split('/')[-2])]
    with ProcessPoolExecutor(8) as p: R=[r for r in p.map(job,ds) if r and r[1]]
    A=collections.Counter();B=collections.Counter();T=collections.Counter();H=0
    for n,near,hits in R:
        seen=set()
        for i,(t,p,g) in enumerate(near):
            q=[x for x in near[max(0,i-3):i] if t-x[0]<=3.2]
            mv=max([math.dist(p[:2],x[1][:2]) for x in q] or [0])
            A[mv>6]+=1;T[(mv>6,g)]+=1
            for h in hits:
                if t<=h[0]<t+1: B[mv>6]+=1;H+=h[1]
    print('场',len(R),'坦克身上>=2只护卫者的秒数 站定/挪动>6码',A[False],A[True],'盗贼被顺劈',B[False],B[True],'每百秒',round(100*B[False]/max(1,A[False]),1),round(100*B[True]/max(1,A[True]),1))
    print({k:v for k,v in T.items()})
