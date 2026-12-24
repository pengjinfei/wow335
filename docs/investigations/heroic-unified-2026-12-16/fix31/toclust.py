# 冠军试炼：嗜血时间窗对第三阶段的覆盖，与三阶段时长、死亡、最低血
import gzip,glob,re,statistics as st
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(d):
    try:
        b=[];lust=[];dead=[];mx=0;mn={};marks=[];hp={}
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            if '\t67875\t' not in l and '\t32182\t' not in l and '\t2825\t' not in l and '\t67882\t' not in l and '\tdeath\t' not in l: continue
            p=l.rstrip('\n').split('\t');t=int(p[0])/1000
            if p[1]=='damage' and p[4]=='67875' or (len(p)>5 and p[1]=='damage' and p[5]=='67875'): b.append(t)
            elif p[4] in('32182','2825') and p[1]=='spell': lust.append(t)
            elif p[4]=='67882' and 'aura:on' in p[7]: marks.append((round(t),p[2]))
            elif p[1]=='death' and p[2].isdigit() and int(p[2])>=1000: dead.append(t)
            if p[4]=='67875' and 'aura:on' in p[7]: mx=max(mx,int(p[6] or 0))
        if len(b)<5: return None
        a,z=b[0],b[-1]
        # 嗜血 40 秒；只取与三阶段最近的一次
        ov=max([max(0,min(z,x+40)-max(a,x)) for x in lust] or [0])
        near=min([a-x for x in lust if x<=z] or [9999],key=abs)
        return d[len(D):],a,z-a,ov,near,mx,sum(1 for x in dead if a<=x<=z+2),len(set(marks)),[round(x-a) for x in lust]
    except Exception as e: return None
if __name__=='__main__':
    ds=glob.glob(D+'*/realm*')
    with ProcessPoolExecutor(10) as ex: R=[r for r in ex.map(one,ds,chunksize=4) if r]
    print(len(R),'场')
    for nm,f in (('覆盖>=15秒',lambda r:r[3]>=15),('覆盖5-15秒',lambda r:5<=r[3]<15),('覆盖<5秒',lambda r:r[3]<5)):
        v=[r for r in R if f(r)]
        if v: print(nm,len(v),'场 三阶段中位 %.1f 秒 最长 %.1f 叠层中位 %s 三阶段死人场 %d'%(st.median(r[2] for r in v),max(r[2] for r in v),st.median(r[5] for r in v),sum(r[6]>0 for r in v)))
    for r in sorted(R,key=lambda r:-r[6])[:12]: print(r[0],'三阶段%.0f秒'%r[2],'嗜血覆盖%.0f'%r[3],'叠%d'%r[5],'死%d'%r[6],'嗜血相对三阶段开始',r[8])
    print('嗜血相对三阶段开始的时刻(全部)',sorted(x for r in R for x in r[8])[-60:])
