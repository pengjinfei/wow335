"""crossup.py <批次通配>：没进战斗时坦克在远离一只没开的怪，队员却朝它走近（擦身而过）
一次 = 2 秒内坦克离怪远了 >=4 码、队员离怪近了 >=4 码、开始时队员比坦克离怪远、结束时怪离队员 <=26 码；其后 4 秒内该怪先打该队员算“惊醒”"""
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
U=re.compile(r'unit:pos=([-\d.]+),([-\d.]+),([-\d.]+) .*?hp=(\d+)/.*?combat=(\w+)')
def one(f):
    P=collections.defaultdict(dict);M=collections.defaultdict(dict);C=collections.defaultdict(dict);E=[];tank=None;dead=[];out=[]
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000;x=c[7]
        if x.startswith('pos:'): P[s][c[2]]=tuple(map(float,x[4:].split(',')[:3]))
        elif x.startswith('unit:'):
            m=U.match(x)
            if m and m[5]=='false' and m[4]!='0' and '/100 ' not in x: M[s][c[2]]=tuple(map(float,m.group(1,2,3)))
        elif x.startswith('resource:'): C[s][c[2]]='in_combat=true' in x
        elif x.startswith('tank_state:'): tank=c[2]
        elif x.startswith('creature_engage:'): E.append((s,c[2],c[3]))
        elif c[1]=='death': dead.append((s,c[2]))
    last={}
    for s in sorted(M):
        if s-2 not in P or s not in P or any(C[s-2].values()): continue
        a,b=P[s-2],P[s]
        if tank not in a or tank not in b: continue
        for g,q in M[s].items():
            t0,t1=math.dist(a[tank],q),math.dist(b[tank],q)
            if t1-t0<4: continue
            for w in b:
                if w==tank or w not in a: continue
                w0,w1=math.dist(a[w],q),math.dist(b[w],q)
                if w0-w1>=4 and w0>t0 and w1<=26 and s-last.get(w,-9)>5:
                    last[w]=s; hit=any(e[1]==g and e[2]==w and 0<=e[0]-s<=4 for e in E)
                    die=any(d[1]==w and 0<=d[0]-s<=8 for d in dead)
                    toward=math.dist(b[tank],a[w])<math.dist(a[tank],a[w]); out.append((f.split('/')[-3]+'/'+f.split('/')[-2],s,w,round(w0),round(w1),round(t0),round(t1),hit,die,toward))
    return out
if __name__=='__main__':
    fs=sorted(f for a in sys.argv[1:] for f in glob.glob(D+a+'/realm*/events.tsv.gz'))
    with ProcessPoolExecutor(6) as p: R=[r for x in p.map(one,fs) for r in x]
    print('坦克朝队员走来: ',sum(r[9] for r in R),'其中惊醒',sum(r[7] and r[9] for r in R));print(len(fs),'场 擦身',len(R),'惊醒',sum(r[7] for r in R),'其后8秒死',sum(r[8] for r in R))
    for r in R:
        if r[7] or r[8]: print(*r)
