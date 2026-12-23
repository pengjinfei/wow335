# 古达克 215/240/260 组首次接战：打谁、坦克是否最近、15 秒内非坦最低血/死亡、坦克位置；gd260.py dirs
import sys,gzip,re,glob,math,collections,statistics as st
from concurrent.futures import ProcessPoolExecutor
G={'215':{'127016','127026','127027'},'240':{'127014','127015','127025'},'260':{'127017','127028','127029'}}
def job(d):
    try:
        if 'heroic-gd' not in open(d+'/request.json').read(): return
        g={}
        for r in glob.glob(d+'/rosters/*slot-*.tsv'):
            kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
        tk=next(k for k,v in g.items() if v=='paladin');P={};o={}
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000
            if t>400: break
            if c[1]=='state' and c[2] in g and c[7].startswith('pos:'): P[c[2]]=tuple(map(float,c[7][4:].split(',')))
            m=re.match(r'resource:hp=(\d+)/(\d+)',c[7])
            if m and c[2] in g and c[2]!=tk:
                for x in o.values():
                    if x['t']<=t<x['t']+15: x['hp']=min(x['hp'],100*int(m[1])/int(m[2]))
            if c[1]=='death' and c[2] in g:
                for x in o.values():
                    if x['t']<=t<x['t']+15: x['dead']+=1
            if c[7].startswith('creature_engage'):
                s=re.search(r'spawn_id=(\d+)',c[7]);q=re.search(r'pos=([-\d.]+),([-\d.]+)',c[7])
                for n,ids in G.items():
                    if s and s[1] in ids and n not in o and tk in P:
                        q=tuple(map(float,q.groups()));o[n]=dict(t=t,v=g.get(c[3],'?'),dt=math.dist(P[tk][:2],q),dn=min((math.dist(P[k][:2],q),g[k]) for k in P if k!=tk),hp=100,dead=0,tp=tuple(map(round,P[tk][:2])))
        return d[-24:],o
    except Exception as e: return
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e: R=[r for r in e.map(job,sys.argv[1:]) if r]
    for n in G:
        X=[(r[0],r[1][n]) for r in R if n in r[1]];N=[x for x in X if x[1]['v']!='paladin']
        print(n,'runs',len(X),'first on non-tank',len(N),collections.Counter(x[1]['v'] for x in N),'tank not nearest',sum(x[1]['dn'][0]<x[1]['dt'] for x in X),'nontank<40%:',sum(x[1]['hp']<40 for x in X),'of them first on nontank',sum(x[1]['hp']<40 for x in N),'dead',sum(x[1]['dead'] for x in X))
        for x in sorted(X,key=lambda x:x[1]['hp'])[:6]: print('   ',x[0],{k:(round(v,1) if isinstance(v,float) else v) for k,v in x[1].items()})
