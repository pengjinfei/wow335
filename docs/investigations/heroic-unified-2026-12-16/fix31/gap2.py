# 盗贼 reach melee 被拦的 tick，按 tick 内出现的目标名 + 事件里该类怪最近一只的几何，拆原因
import sys,gzip,re,glob,collections,math
from concurrent.futures import ProcessPoolExecutor
EN={'Dark Rune Stormcaller':'27984','Iron Golem Custodian':'27985','Dark Rune Protector':'27983'}
def job(d):
    if 'heroic-hos' not in open(d+'/request.json').read(): return
    N=collections.Counter();st={};rows=[];ms=0;nm=re.compile(r'target name: ([^,]+), spellid: \d+, bot name: (\w+)')
    for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace'):
        if l.startswith('tribunal-ranged-probe'): ms=int(re.search(r'app_ms=(\d+)',l)[1]);continue
        m=nm.search(l)
        if m and m[2] in st and m[1] in EN: st[m[2]][3]=EN[m[1]];continue
        n,_,r=l.partition(' ')
        if 'A:mutilate' in r: N[n]+=1
        if '--- AI Tick ---' in r:
            if n in st: rows.append((n,)+tuple(st[n]))
            st[n]=[ms,0,0,None]
        elif n in st:
            if 'made action reach melee useless' in r and 'tribunal of ages' in r: st[n][1]=1
            elif 'T:tribunal melee front' in r: st[n][2]=1
    if not N: return
    rg=N.most_common(1)[0][0];R=[x[1:] for x in rows if x[0]==rg and x[1]]
    # 事件
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    ev=collections.defaultdict(dict)
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])//1000
        if c[1]=='state' and c[2] in g and c[7].startswith('pos:'): ev[t][g[c[2]]]=tuple(map(float,c[7][4:].split(',')))
        elif c[7].startswith('unit:pos') and c[5] in('27983','27984','27985') and 'alive=true' in c[7]:
            m=re.match(r'unit:pos=(\S+)',c[7]);ev[t].setdefault('u',[]).append((c[5],tuple(map(float,m[1].split(',')))))
    C=collections.Counter();last=None;lt=0;dt=[]
    for i,(t,b,f,n) in enumerate(R):
        if n: last,lt=n,t
        if not b or f: continue
        # tick 时长：本 tick 到下一个，封顶 600ms
        step=.46
        name=last if t-lt<5000 else '?'
        e=ev.get(t//1000) or ev.get(t//1000+1) or {};rp=e.get('rogue');tp=e.get('paladin');why='?'
        cand=[p for k,p in e.get('u',[]) if k==name]
        if cand and rp and tp:
            H=(915,355);far=[p for p in cand if math.dist(p[:2],H)>20]
            why='all>20' if len(far)==len(cand) else 'some>20' if far else 'none>20'
            if far: q=min(far,key=lambda p:math.dist(p[:2],rp[:2]));dt.append((math.dist(q[:2],H),math.dist(q[:2],tp[:2]),q[2]))
        C[name,why]+=1
    return d[-14:],C,dt,len(R)
if __name__=='__main__':
    T=collections.Counter();n=0;Q=[]
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(job,[l.strip() for l in open(sys.argv[1])]):
            if r: n+=1;T+=r[1];Q+=r[2]
    print(n,'ticks/run');[print(k,round(v/n,1)) for k,v in T.most_common()]
    Q.sort(key=lambda x:x[0]);print('stormcaller>20 hold dist quartiles',[round(Q[int(len(Q)*p)][0],1) for p in(.1,.25,.5,.75,.9)])
    a=[x[1] for x in Q];a.sort();print('its dist to tank',[round(a[int(len(a)*p)],1) for p in(.1,.25,.5,.75,.9)])
    for lo,hi in((20,25),(25,30),(30,36),(36,60)):
        z=[x for x in Q if lo<x[0]<=hi];print(lo,hi,round(len(z)/n,1),'tank<=15',round(sum(x[1]<=15 for x in z)/n,1),'z med',round(sorted(x[2] for x in z)[len(z)//2],1) if z else '')
