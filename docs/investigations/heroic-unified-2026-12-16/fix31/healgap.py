"""healgap.py：矿坑泰兰努斯战，牧师离坦克 40 码以上的最长连续秒数、期间坦克最低血、战斗中死亡。用法 healgap.py <批次通配>..."""
import gzip,sys,glob,os,json,math,re
from multiprocessing import Pool
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(r):
    try:
        if '-pos-' not in json.load(open(r+'/terminal.json'))['scenario']: return
    except Exception: return
    P={};H={};heal=set();dead=[];tank=set();T0=None;last=0
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8: continue
        s=int(c[0])//1000; x=c[7]
        if x.startswith('heal_actions'): heal.add(c[2])
        elif x.startswith('tank_actions'): tank.add(c[2])
        elif x.startswith('pos:'): P.setdefault(s,{})[c[2]]=tuple(map(float,x[4:].split(',')[:2]))
        elif x.startswith('resource:hp='):
            m=re.match(r'resource:hp=(\d+)/(\d+)',x); H.setdefault(s,{})[c[2]]=int(m[1])/int(m[2])
        elif c[1]=='death' and 'death_snapshot' in x: dead.append((s,c[2]))
        if c[1]=='damage' and c[4] in ('69155','69627','69629','69275','69246','69238','69645','69172','69189'): 
            T0=T0 or s
    if not heal or not tank: return
    h=max(heal); t=max(tank); end=max(P)
    # 泰兰努斯平台：x 960-1060, y 120-215, z~628
    run=best=0;bs=0;lo=1;blo=1
    for s in sorted(P):
        a,b=P[s].get(h),P[s].get(t)
        if not a or not b or not(950<b[0]<1070 and 110<b[1]<220): run=0;lo=1;continue
        if math.dist(a,b)>40: run+=1; lo=min(lo,H.get(s,{}).get(t,1))
        else: run=0;lo=1
        if run>best: best,bs,blo=run,s,lo
    d=[(s,'坦' if u==t else '牧' if u==h else '输出') for s,u in dead if s in P and 950<P[s].get(u,(0,0))[0]<1070 and 110<P[s].get(u,(0,0))[1]<220]
    return best,round(blo,2),bs,r[len(D):],d
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(D+g+'/realm*') if os.path.exists(r+'/events.tsv.gz')]
    with Pool(9) as p: R=sorted(filter(None,p.imap_unordered(one,rs,4)),reverse=True)
    print('矿坑场次',len(R),'间隔>=10秒',sum(x[0]>=10 for x in R),'>=20秒',sum(x[0]>=20 for x in R))
    for x in R:
        if x[0]>=10 or x[4]: print(*x)
