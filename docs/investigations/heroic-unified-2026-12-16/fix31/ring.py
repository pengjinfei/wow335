# 战后站在冰里 ≥5 秒没挪窝的人：旧射线条件（直线全程在网格上）与新寻路条件各能找到几个安全点
import sys,gzip,re,math,collections
sys.path.insert(0,'/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/docs/investigations/heroic-unified-2026-12-16/fix31')
import dt
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def stuck(run):
    pos={};since={};pat=collections.defaultdict(list);com={};hit={};out={}
    for l in gzip.open(D+run+'/events.tsv.gz','rt',errors='replace'):
        p=l.rstrip('\n').split('\t')
        if len(p)<8: continue
        s=p[-1];t=int(p[0]) if p[0].isdigit() else 0
        if s.startswith('pos:') :
            q=tuple(map(float,s[4:].split(',')))
            if pos.get(p[2])!=q: pos[p[2]]=q;since[p[2]]=t
        elif 'aoe:id' in s and p[4]=='51103':
            m=re.search(r'pos=([-\d.,]+)',s); pat[t//1000].append(tuple(map(float,m.group(1).split(','))))
        elif s.startswith('resource:'): com[p[2]]='in_combat=true' in s
        elif p[1]=='damage' and p[4]=='51103' and int(p[6] or 0)>0:
            w=p[3]
            if com.get(w) is False and w in since and t-since[w]>=5000:
                P=pat.get(t//1000) or pat.get(t//1000-1)
                if P and (w,since[w]) not in out: out[w,since[w]]=[t,pos[w],P,0]
                if (w,since[w]) in out: out[w,since[w]][3]=t-since[w]
    return list(out.items())
def ev(run):
    st=stuck(run); r=[]
    if not st: return run,r
    m=dt.Mesh(578);q=dt.Q(m,0xffff,0)
    for (w,_),(t,a,P,dur) in st:
        clear=lambda x,y:all(math.dist((x,y),b[:2])>=21 for b in P)
        inside=[round(math.dist(a[:2],b[:2]),1) for b in P]
        n=ray=0;best=None
        for k in range(1,11):
            for i in range(12):
                g=i*math.pi/6;b=(a[0]+math.cos(g)*5*k,a[1]+math.sin(g)*5*k,a[2])
                if not clear(b[0],b[1]): continue
                pp=[b[1],b[2],b[0]];e=q.nearest(pp,(1,3,1))
                if not e or math.dist((e[2][0],e[2][2]),(pp[0],pp[2]))>.5: continue
                n+=1
                s0=[a[1],a[2],a[0]];r0=q.poly(s0)[0]
                path=q.find(r0,e[1],s0,pp)
                if path[-1]!=e[1]: continue
                L=[v for v,_,_ in q.straight(s0,pp,path,74)]
                ln=sum(math.dist(L[z],L[z+1]) for z in range(len(L)-1))
                if len(L)==2: ray+=1
                if best is None or ln<best[0]: best=(round(ln,1),round(5*k),i*30)
            if best and best[0]<=5*(k+1): break
        r.append((w,t,'静止ms',dur,'离各圈心',inside,'有地面的安全点',n,'直线可达',ray,'最短路',best))
    return run,r
if __name__=='__main__':
    R=['hfull762/realm2','lpass62/realm5','hfull652/realm2','ldrop60/realm2','hdrop60/realm4','hdrop60/realm3','hdrop60/realm5','lcover60/realm2','hpass62/realm5','lpass63/realm5']
    with ProcessPoolExecutor(6) as ex:
        for run,r in ex.map(ev,R):
            print(run)
            for x in r: print('  ',*x)
