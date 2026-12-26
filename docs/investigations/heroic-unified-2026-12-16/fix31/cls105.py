# 真实被抢（比>=1）分类：坦克离怪距离、怪在 3 秒前是否已在坦克手上够久、抢走者最后 2 秒造成的伤害类型
import glob,gzip,re,sys,collections,os
from multiprocessing import Pool
F=__import__('os').path.dirname(__import__('os').path.abspath(__file__)); sys.path.insert(0,F)
import over; from sdbc import load
S=load(); C=collections.Counter
def one(r):
    Z=[z for z in (over.one(r) or []) if z[5]>=1]
    if not Z: return []
    L=[l.rstrip('\n').split('\t') for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace')]; L=[c for c in L if len(c)>7 and c[0].isdigit()]
    T=C(c[2] for c in L if c[1]=='spell' and c[4] in('48827','48952','53595')); tk=T.most_common(1)[0][0]; P=collections.defaultdict(dict); out=[]
    for c in L:
        if c[7].startswith('pos:'): P[c[2]][int(c[0])//1000]=tuple(map(float,c[7][4:].split(',')[:2]))
    for z in Z:
        t1=z[9]; g=None
        us=[(int(c[0])/1000,c[2],c[3],c[7]) for c in L if c[7].startswith('unit:') and c[5]==z[1] and t1-8<=int(c[0])/1000<=t1+1]
        for t,u,v,x in us:
            if len(v)==4 and v!=tk and abs(t-t1)<1.1 and re.search(r't1=%s:'%v,x): g=u;vv=v
        if not g: continue
        td=[];od=[];th=[]
        for t,u,v,x in us:
            if u!=g or t>t1+.5: continue
            q=re.match(r'unit:pos=([-\d.]+),([-\d.]+)',x); s=int(t)
            for w,a in((tk,td),(vv,od)):
                p=P[w].get(s) or P[w].get(s-1)
                if p and q: a.append(round(((p[0]-float(q[1]))**2+(p[1]-float(q[2]))**2)**.5,1))
            m=dict(re.findall(r't\d=(\d+):(\d+)',x)); th.append((int(m.get(vv,0)),int(m.get(tk,0))))
        dm=C()
        for c in L:
            if c[2]==vv and c[3]==g and c[1]=='damage' and t1-3<=int(c[0])/1000<=t1+.3 and c[6].isdigit(): dm[(S.get(int(c[4])) or {'name':'普攻'})['name'][:18]]+=int(c[6])
        tt=sum(int(c[6]) for c in L if c[2]==tk and c[3]==g and c[1]=='damage' and t1-4<=int(c[0])/1000<=t1 and c[6].isdigit())
        out.append((z[0],z[1],z[3],z[5],z[6],td[-3:],od[-1:],th[-4:],dict(dm.most_common(4)),tt,r,t1))
    return out
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(g+'/realm*'))]
    with Pool(6) as p: Z=[o for q in p.map(one,rs) for o in q]
    far=lambda o: bool(o[5]) and min(o[5])>8
    n=len(rs); print(n,'场',len(Z),'次','每场',round(len(Z)/n,2))
    for k in '贼萨法牧':
        q=[o for o in Z if o[2]==k]; print(k,len(q),'坦远',sum(map(far,q)),'坦近但 4 秒没打它',sum(not far(o) and o[9]==0 for o in q),'坦近且在打',sum(not far(o) and o[9]>0 for o in q))
    if os.environ.get('V'):
        for o in Z:
            if o[2]==os.environ['V']: print(*o[:10],o[10][-16:],o[11])
