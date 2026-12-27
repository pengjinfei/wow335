# 多怪开打（8 秒内没有怪在打队员之后，2 只以上开打、开打时全打坦克）：牧师首个治疗后 4 秒内有没有这批怪转去打牧师
# 用法（在批次目录下跑）：python3 healturn.py '<批次通配>'...
import gzip,glob,re,sys,collections
from multiprocessing import Pool
S={'48066','48068','48113'}
def one(r):
    V=collections.defaultdict(dict);sp=[];pr=collections.Counter();tank=None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        ms=int(c[0]);d=c[7]
        if d.startswith('tank_state:'): tank=c[2]
        elif d.startswith('unit:pos') and 'combat=true' in d and 'alive=true' in d:
            m=re.search(r' victim=(\d+)',d) or re.search(r' t1=(\d+):',d)
            if m and len(m[1])==4: V[ms//1000][c[2]]=m[1]
        elif c[1]=='spell' and len(c[2])==4:
            if c[4] in S: pr[c[2]]+=1
            if c[4] in S or c[4] in ('48071','48063','53007','48072','48089'): sp.append((ms/1000,c[2]))
    if not pr or not tank: return []
    P=pr.most_common(1)[0][0]; out=[]; last=-99
    for t in sorted(V):
        if t-last>8:
            u={k:v for x in (t,t+1) for k,v in V.get(x,{}).items()}
            if len(u)>=2 and all(v==tank for v in u.values()):
                h=next((x for x,w in sp if w==P and x>=t),None)
                if h and h-t<8:
                    out.append((h-t,any(V.get(x,{}).get(k)==P for k in u for x in range(int(h)+1,int(h)+5))))
        last=t
    return out
if __name__=='__main__':
    for g in sys.argv[1:]:
        rs=[r for p in g.split(',') for r in glob.glob(p+'/realm*') if glob.glob(r+'/events.tsv.gz')]
        with Pool(4) as p: Z=[x for z in p.map(one,rs) for x in z]
        print(g,len(rs),'场 开打',len(Z),'转向牧师 %.1f%%'%(100*sum(x[1] for x in Z)/max(len(Z),1)),'首个治疗中位 %.1f'%sorted(x[0] for x in Z)[len(Z)//2])
        for a,b in ((0,1),(1,2),(2,3),(3,5),(5,8)):
            e=[x for x in Z if a<=x[0]<b]
            if e: print('   %d-%d 秒 %d 次 转向 %.0f%%'%(a,b,len(e),100*sum(x[1] for x in e)/len(e)))
