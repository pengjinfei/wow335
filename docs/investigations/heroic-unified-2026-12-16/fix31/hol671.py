# pack 671：坦克站在拉怪点(1350.6,-158.1)8码内时蒸汽怪接战(creature_engage 坦克)；接战前后坦克位置、牧师距离、25秒内坦克最低血、死亡
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
SP={'126949','126950','126960'}
def job(d):
    try:
        if 'heroic-hol' not in open(d+'/request.json').read(): return
        g={}
        for r in glob.glob(d+'/rosters/*slot-*.tsv'):
            kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
        tk=next(k for k,v in g.items() if v=='paladin');pr=next(k for k,v in g.items() if v=='priest')
        P={};t0=None;mn=100;far=0;p0=None;dead=0;sp=None;ds=None;shot=None;t10=None
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000
            if c[1]=='state' and c[2] in(tk,pr) and c[7].startswith('pos:'):
                P[c[2]]=tuple(map(float,c[7][4:].split(',')))
                if t0 and t<t0+25 and c[2]==pr: far+=math.dist(P[pr],P[tk])>40
                if t0 and t10 is None and t>t0+10 and c[2]==tk: t10=tuple(map(round,P[tk][:2]))
            m=re.match(r'resource:hp=(\d+)/(\d+)',c[7])
            if m and c[2]==tk and t0 and t<t0+25: mn=min(mn,100*int(m[1])/int(m[2]))
            if c[1]=='spell' and c[2]==tk and c[4] in('48827','48826','32700') : shot=t
            if c[7].startswith('creature_engage') and 'spawn_id=' in c[7] and not t0 and tk in P:
                s=re.search(r'spawn_id=(\d+)',c[7])[1]
                if s in SP: t0=t;sp=s;p0=tuple(map(round,P[tk][:2]));ds=round(math.dist(P[tk],P[pr]));q=shot and round(t-shot,1);who=g.get(c[3],c[3])
            if t0 and c[1]=='death' and c[2] in g and t<t0+35: dead+=1
        return t0 and (d[-24:],round(t0),sp,'by',who,'tank',p0,'t+10',t10,'prdist',ds,'shield ago',q,'minhp',round(mn),'far',far,'dead',dead)
    except StopIteration: return
    except Exception as e: return (d,repr(e))
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e: R=[r for r in e.map(job,sys.argv[1:]) if r]
    B=[r for r in R if len(r)<5];R=[r for r in R if len(r)>5];print(len(R),len(B),B[:1])
    loc=[r for r in R if r[8] and r[8][1]>-175];print('fought at pull spot',len(loc));[print(*r) for r in sorted(loc,key=lambda r:r[14])]
    oth=[r for r in R if r not in loc];print('others',len(oth),'minhp<40',sum(r[14]<40 for r in oth),'dead',sum(r[18]>0 for r in oth));[print(*r) for r in sorted(oth,key=lambda r:r[14])[:8]]
