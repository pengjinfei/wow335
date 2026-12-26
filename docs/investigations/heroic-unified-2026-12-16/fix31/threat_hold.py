# 1 秒采样：输出占第二仇恨、坦克占第一且被打时，比值分布；抢走前 1-3 秒的比值；若比值>=X 就停手，会停掉多少输出秒
import glob,gzip,re,sys,collections
from multiprocessing import Pool
XS=(.8,.9,1.0,1.05,1.1)
def one(r):
    T=collections.Counter();U=collections.defaultdict(list);P={};pos=collections.defaultdict(dict)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])//1000
        if c[1]=='spell' and len(c[2])==4 and c[4] in('48827','48952','53595'): T[c[2]]+=1
        elif c[7].startswith('pos:') and len(c[2])==4:
            try: pos[c[2]][t]=tuple(map(float,c[7][4:].split(',')[:2]))
            except ValueError: pass
        elif c[7].startswith('unit:') and 'combat=true' in c[7]:
            m=re.search(r't1=(\d+):(\d+)(?: t2=(\d+):(\d+))?',c[7]); q=re.match(r'unit:pos=([-\d.]+),([-\d.]+)',c[7]); h=re.search(r'hp=\d+/(\d+)',c[7])
            if m and m[3]: U[c[2]].append((t,c[3],m[1],int(m[2]),m[3],int(m[4]),(float(q[1]),float(q[2])),int(h[1]),c[5]))
    if not T: return None
    tk=T.most_common(1)[0][0]; o=collections.Counter()
    for g,q in U.items():
        for i,(t,v,a,x,b,y,p,h,e) in enumerate(q):
            if v!=tk or h<40000 or x<2000 and y<2000: continue
            k,m=(b,y/max(x,1)) if a==tk else (a,x/max(y,1)) if b==tk else (None,0)
            if not k: continue
            o['秒']+=1
            for X in XS: o['停%s'%X]+=m>=X
            nx=[z for z in q[i+1:i+3] if z[0]-t<=2]
            if any(z[1]==k and z[2]==k for z in nx):
                o['抢']+=1
                pp=pos[k].get(t) or pos[k].get(t-1); d=((pp[0]-p[0])**2+(pp[1]-p[1])**2)**.5 if pp else -1
                o['抢近' if d<9 else '抢远']+=1
                for X in XS: o['前兆%s'%X]+=m>=X
    return o
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(g+'/realm*'))]
    with Pool(5) as p: Z=sum((o for o in p.map(one,rs) if o),collections.Counter())
    print(len(rs),Z['秒'],'抢',Z['抢'],'近',Z['抢近'],'远',Z['抢远'])
    for X in XS: print(X,'停手秒占比 %.1f%%'%(100*Z['停%s'%X]/Z['秒']),'抢走前 1-2 秒已达到 %d/%d'%(Z['前兆%s'%X],Z['抢']))
