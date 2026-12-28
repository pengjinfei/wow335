"""meleeice.py <批次>...：泰兰努斯战（有寒冰冲击时）盗贼离首领太远的秒数、期间跑的码数、掉头次数、吃到的冰伤；每场一行，末尾平均。"""
import sys,math,glob,gzip,os,re,collections,statistics as st
from multiprocessing import Pool
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(r):
    pos=collections.defaultdict(dict);ice=set();boss={};rogue=None;dmg=0
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8: continue
        s=int(c[0])//1000;x=c[7]
        if x.startswith('pos:'): pos[s][c[2]]=tuple(map(float,x[4:].split(',')[:2]))
        elif x.startswith('aoe:') and c[4] in('69628','69238'): ice.add(s)
        elif x.startswith('unit:') and c[5]=='36658':
            m=re.search(r'pos=([-\d.]+),([-\d.]+)',x)
            if m: boss[s]=(float(m[1]),float(m[2]))
        if c[4] in('48638','57993','57970','6774') and c[2] in pos.get(s,pos.get(s-1,{})): rogue=rogue or c[2]
        if c[1]=='damage' and c[4] in('69628','69238') and rogue and c[3]==rogue: dmg+=int(c[6] or 0)
    if not ice or not rogue: return r,None
    far=run=turn=0;last=None
    for s in sorted(ice):
        p,q,b=pos[s].get(rogue),pos.get(s-1,{}).get(rogue),boss.get(s)
        if not p or not q or not b: last=None;continue
        if math.dist(p,b)<=8: last=None;continue
        far+=1;v=(p[0]-q[0],p[1]-q[1]);d=math.hypot(*v);run+=d
        if d>2:
            if last and v[0]*last[0]+v[1]*last[1]<-.5*d*math.hypot(*last): turn+=1
            last=v
    return r,(len(ice),far,round(run),turn,dmg)
if __name__=='__main__':
    for g in sys.argv[1:]:
        rs=[r for r in sorted(glob.glob(D+g+'/realm*')) if os.path.exists(r+'/events.tsv.gz')]
        with Pool(8) as p: R=[z for z in p.map(one,rs,1) if z[1]]
        print(g,len(R),'场 冰面秒/太远秒/跑码/掉头/冰伤 平均',[round(st.mean(z[1][k] for z in R),1) for k in range(5)] if R else ''," ".join("%s:%d/%d/%d"%(z[0][-1],*z[1][1:4]) for z in R))
