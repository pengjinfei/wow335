# 坦克战斗中且 <80% 血的每一秒，牧师（活着）处在：战斗标记有/无 × 引擎 战斗/非战斗；以及这一秒有没有放治疗
import gzip,glob,re,sys,collections
from multiprocessing import Pool
def one(f):
    n=collections.Counter(); hc={}; tk={}; eng={}; e=None; cast=set(); hb=tb=None; act={}
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000; d=c[7]
        if d.startswith('resource:') and ' mt=1' in d:
            hb=c[2]; m=re.search(r'in_combat=(\w+) alive=(\w+)',d)
            if m: hc[s]=(m[1]=='true',m[2]=='true')
        elif d.startswith('heal_strategies:0:'): e='N' if re.search(r'[ ,]nc,',d) else 'C'; eng[s]=e
        elif d.startswith('heal_actions:'): act[s]=act.get(s,'')+d
        elif d.startswith('tank_state:'):
            tb=c[2]; m=re.search(r'combat=(\w+) alive=(\w+) hp=(\d+)',d)
            if m: tk[s]=(m[1]=='true',m[2]=='true',int(m[3]))
        elif c[1]=='spell' and c[2]==hb and c[3] not in ('0',hb): cast.add(s)
    mx=max((v[2] for v in tk.values()),default=1); cur=None; seg=[]; g=None
    for s in range(min(tk,default=0),max(tk,default=0)+1):
        cur=eng.get(s,cur)
        if s not in hc or s not in tk or not hc[s][1] or not tk[s][0]: continue
        for lim in (80,50):
            if tk[s][2]<lim*mx/100: n[(lim,'标记' if hc[s][0] else '无标记',cur or '?')]+=1; n[(lim,'标记' if hc[s][0] else '无标记',cur or '?','施法')]+=s in cast
        if not hc[s][0] and cur=='N' and tk[s][2]<.8*mx:
            if g and s-g[1]<=2: g[1]=s; g[2]=min(g[2],tk[s][2])
            else:
                if g: seg.append(g)
                g=[s,s,tk[s][2]]
    if g: seg.append(g)
    return n,[('/'.join(f.split('/')[-3:-1]),a,b-a+1,round(100*h/mx)) for a,b,h in seg]
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/events.tsv.gz')]
    N=collections.Counter(); S=[]
    with Pool(4) as p:
        for n,s in p.imap_unordered(one,fs): N+=n; S+=s
    print(len(fs),'场')
    for k in sorted((k for k in N if len(k)==3),key=str): print(k,N[k],'秒 施法秒',N[k+('施法',)])
    print('非战斗引擎段',len(S),'>=3秒',sum(x[2]>=3 for x in S)); [print(x) for x in sorted((x for x in S if x[2]>=3),key=lambda x:x[3])[:25]]
