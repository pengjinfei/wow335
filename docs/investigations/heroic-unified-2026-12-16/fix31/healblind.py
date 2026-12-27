# 冰锥隧道：牧师“躲冰锥 OK”之后 60 行牧师动作内“走近伤员”出现次数；按 raidtest 事件统计牧师在队友 <50% 血时 3 秒没给那人任何治疗的次数
import gzip,glob,re,sys,collections
from multiprocessing import Pool
def one(r):
    pr=collections.Counter(); H=collections.defaultdict(list); hp=collections.defaultdict(list); dead=[]; ice=[]; dun='heroic-pos' in open(r+'/request.json').read()
    if not dun: return None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='spell' and c[4] in('48066','48068','48113','48071'): pr[c[2]]+=1; H[c[2]].append((t,c[3]))
        elif c[7].startswith('heal_actions') and 'collapsing icicle - OK' in c[7]: ice.append(t)
        elif c[7].startswith('resource:hp='):
            h,m=map(int,re.match(r'resource:hp=(\d+)/(\d+)',c[7]).groups()); hp[c[2]].append((t,h/max(m,1)))
        elif c[1]=='death' and len(c[2])==4: dead.append((t,c[2]))
    P=pr.most_common(1)[0][0]; n=late=0; ex=[]
    for v,q in hp.items():
        if v==P: continue
        pre=1
        for t,x in q:
            if 0<x<.5<=pre and any(abs(t-i)<6 for i in ice):
                n+=1; ok=any(s==v and t-1<=u<=t+3 for u,s in H[P])
                if not ok: late+=1; ex.append((r[-22:],round(t),v,round(x,2),any(d==v and t<=u<=t+10 for u,d in dead)))
            pre=x
    return n,late,ex,len(ice)
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(g+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with Pool(4) as p: Z=[z for z in p.map(one,rs) if z]
    print(len(Z),'场矿坑 冰锥附近队友掉到半血以下',sum(z[0] for z in Z),'3 秒内牧师没治疗他',sum(z[1] for z in Z)); [print(e) for z in Z for e in z[2]]
