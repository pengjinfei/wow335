# 凯雷塞斯：用时、每个冰墓的存活秒与各人伤害、坦克目标变化、坦克对冰墓的伤害占比、骷髅打非坦克秒数、死亡
import gzip,re,sys,collections
from multiprocessing import Pool
def one(r):
    E={};tank=None;t0=end=None;tomb=collections.OrderedDict();dm=collections.defaultdict(collections.Counter);sel=[];loose=0;deaths=0;bid=None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;d=c[7]
        if c[5]=='23953' and d.startswith('creature_engage') and t0 is None: t0=t;bid=c[2]
        if t0 is None or (end and t>end): continue
        if d.startswith('tank_state:') and 'tank=true' in d:
            tank=c[2];m=re.search(r'select=(\d+)',d)
            if m and (not sel or sel[-1][1]!=m[1]): sel.append((round(t-t0,1),m[1]))
        m=re.match(r'unit:pos=\S+ o=\S+ hp=(\d+)/\d+ alive=(\w+)',d)
        if m:
            E[c[2]]=c[5]
            if c[5]=='23965' and m[2]=='true': tomb.setdefault(c[2],[t,t,c[3]])[1]=t
            if c[5]=='23970' and m[2]=='true' and c[3] not in('0',tank) and len(c[3])>3: loose+=1
            if c[2]==bid and m[2]=='false': end=t
        if c[1]=='damage' and c[3] in tomb: dm[c[3]][c[2]]+=int(c[6] or 0)
        if c[1]=='death' and len(c[2])>3: deaths+=1
    return r,tank,round((end or t)-t0) if t0 else None,[(round(a[0]-t0),round(a[1]-a[0],1),dict(dm[k])) for k,a in tomb.items()],[(s,E.get(x,x)) for s,x in sel],loose,deaths
if __name__=='__main__':
    # kele.py <批次目录...>：只取城堡场次，最后一行汇总；-v 逐场
    import glob,os
    v='-v' in sys.argv
    rs=[os.path.dirname(q) for b in sys.argv[1:] if b!='-v' for q in sorted(glob.glob(b+'/realm*/request.json')) if 'heroic-uk' in open(q).read() and os.path.exists(os.path.dirname(q)+'/events.tsv.gz')]
    with Pool(6) as p: X=[x for x in p.map(one,rs) if x[2]]
    if v:
        for r,tk,u,tb,sel,lo,de in X: print(r,'用时',u,'冰墓(起,秒,伤害)',tb,'坦',tk,sel[:24],'骷髅打队友',lo,'死亡',de)
    n=len(X); life=sorted(t[1] for x in X for t in x[3]); tk=sum(t[2].get(x[1],0) for x in X for t in x[3]); al=sum(sum(t[2].values()) for x in X for t in x[3])
    print(n,'场；用时中位',sorted(x[2] for x in X)[n//2],'最长',max(x[2] for x in X),'；冰墓',len(life),'存活中位',life[len(life)//2],'最长',life[-1],'；坦克占冰墓伤害 %.0f%%'%(100*tk/al),'；骷髅打队友采样/场 %.1f'%(sum(x[5] for x in X)/n),'；死亡',sum(x[6] for x in X))
