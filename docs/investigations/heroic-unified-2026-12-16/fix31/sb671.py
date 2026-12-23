import sys,gzip,re,glob,math,collections,statistics as st
from concurrent.futures import ProcessPoolExecutor
SP={'126949','126950','126960'}
def job(d):
    try:
        g={}
        for r in glob.glob(d+'/rosters/*slot-*.tsv'):
            kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
        tk=next(k for k,v in g.items() if v=='paladin')
        P={};t0=None;ds=None;shot=None;t10=None;hit=[];tkh=0;dead=[];mnn=100;mn=100;ylo=-999;ts=0;ymax=-999;dcast=[];eng=0
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000
            if t0 and t>t0+45: break
            if c[1]=='state' and c[2] in g and c[7].startswith('pos:'):
                P[c[2]]=tuple(map(float,c[7][4:].split(',')))
                if t0 and t10 is None and t>t0+10 and c[2]==tk: t10=tuple(map(round,P[tk][:2]))
                if t0 and c[2]==tk: ymax=max(ymax,P[tk][1])
            m=re.match(r'resource:hp=(\d+)/(\d+)',c[7])
            if m and c[2] in g and t0:
                v=100*int(m[1])/int(m[2])
                if c[2]==tk: mn=min(mn,v)
                else: mnn=min(mnn,v)
            if c[1]=='spell' and c[2]==tk and c[4] in('48827','48826','32700','62124'): shot=t
            if c[7].startswith('creature_engage') and 'spawn_id=' in c[7]:
                s=re.search(r'spawn_id=(\d+)',c[7])[1]
                if s in SP and not t0: t0=t;sh=shot and t-shot
            if t0 and c[1]=='damage' and c[4]=='59141' and re.search(r'spawn_id=(12694[9]|126950)\b',c[7]):
                if c[3]==tk: tkh+=1
                elif c[3] in g: hit.append(g[c[3]]+'@%d'%(t-t0))
            if t0 and c[1]=='death' and c[2] in g: dead.append(g[c[2]])
        if not t0: return
        return d[-14:],sh is not None and sh<2.5,t10,tkh,hit,round(mn),round(mnn),dead,round(ymax)
    except Exception as e: return (d,repr(e))
if __name__=='__main__':
    with ProcessPoolExecutor(5) as e: R=[r for r in e.map(job,[l.strip() for l in open(sys.argv[1])]) if r]
    print([r for r in R if len(r)<5][:3]);R=[r for r in R if len(r)>5]
    G={'opened, at spot':[],'pulled, at spot':[],'back at hold':[]}
    for r in R:
        k='back at hold' if r[2] and r[2][1]<-195 else ('pulled, at spot' if r[1] else 'opened, at spot');G[k].append(r)
    for k,v in G.items():
        if not v: continue
        n=len(v);print(k,n,'SB nontank/run %.2f'%(sum(len(r[4]) for r in v)/n),'tank/run %.2f'%(sum(r[3] for r in v)/n),'runs with any',sum(bool(r[4]) for r in v),'tank min med',st.median(r[5] for r in v),'nontank min med',st.median(r[6] for r in v),'<40',sum(r[6]<40 for r in v),'dead',sum(map(lambda r:len(r[7]),v)),'ymax med',st.median(r[8] for r in v),max(r[8] for r in v))
    for r in G['back at hold']: print(r)
