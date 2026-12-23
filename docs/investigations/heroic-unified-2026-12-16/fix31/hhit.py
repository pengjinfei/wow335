# 逃亡段盗贼吃憎恶正面技能逐次：挨打前 4 秒位置、与坦克/憎恶几何、血量；hhit.py [-v] dirs
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec']
    tk=next(k for k in g if 'prot' in g[k]);rg=next(k for k in g if 'rogue' in g[k])
    pos=collections.defaultdict(dict);ab=collections.defaultdict(list);oth=collections.defaultdict(list);H=[];hp={};K={};tgt=collections.Counter();inab=set()
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000
        if c[1]=='state' and c[2] in(tk,rg) and c[7].startswith('pos:'):
            pos[s][c[2]]=tuple(map(float,c[7][4:].split(',')))
            if c[2]==rg: hp[s]=c[6]
        elif c[7].startswith('unit:') and 'alive=true' in c[7]:
            m=re.match(r'unit:pos=([-\d.]+),([-\d.]+),([-\d.]+) o=([-\d.]+)',c[7]);p=tuple(map(float,m.groups()))
            (ab if c[5]=='37069' else oth)[s].append((c[5],)+p)
        elif c[1]=='damage' and c[3]==rg and c[4] in('40505','70181') and c[5]=='37069' and int(float(c[6] or 0))>0: H.append((int(c[0]),c[4],int(float(c[6]))))
        elif c[1]=='damage' and c[2]==rg: tgt[c[5] if len(c)>5 else '']+=1
    R=[]
    for ms,sp,v in H:
        s=ms//1000;row=[]
        for t in range(s-4,s+1):
            p=pos.get(t,{});r=p.get(rg);k=p.get(tk)
            if not r or not k: row.append('-');continue
            fr=[]
            for a in ab.get(t,[]):
                dx,dy=r[0]-a[1],r[1]-a[2];ang=abs(math.degrees(math.atan2(dy,dx))-math.degrees(a[4]));ang=min(ang%360,360-ang%360);fr.append((round(math.hypot(dx,dy),1),round(ang)))
            fr.sort();near=min((math.dist(o[1:3],r[:2]) for o in oth.get(t,[])),default=99)
            row.append(f"t{math.dist(r[:2],k[:2]):.0f} ab{fr[:3]} o{near:.0f}")
        R.append((d[-14:],ms/1000,sp,v,hp.get(s),row))
    return R
if __name__=='__main__':
    with ProcessPoolExecutor(6) as e:
        for r in e.map(job,sys.argv[1:]):
            for x in r: print(*x[:5]);print('    ',' | '.join(x[5]))
