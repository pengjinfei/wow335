# 牧师“选目标→丢弃”在队伍战斗中出现多少次：按副本
import gzip,glob,re,sys,collections
from multiprocessing import Pool
def one(f):
    run='/'.join(f.split('/')[-3:-1]); prev=None; n=collections.Counter(); hp={}; mx=1; hits=[]; ic=False; tc=False; h=0
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000; d=c[7]
        if d.startswith('resource:') and ' mt=1' in d: ic='in_combat=true' in d
        elif d.startswith('tank_state:'):
            m=re.search(r'combat=(\w+) alive=(\w+) hp=(\d+)',d)
            if m: tc=m[1]=='true'; h=int(m[3]); mx=max(mx,h)
        elif d.startswith('heal_actions:') and tc:
            for a in re.findall(r'A:([^|]*?) - OK',d):
                if a=='drop target' and prev=='dps assist':
                    n['循环','有标记' if ic else '无标记']+=1
                    if h<.7*mx: n['循环且坦<70','有标记' if ic else '无标记']+=1; hits.append((run,s,round(100*h/mx)))
                prev=a
    return n,hits
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/events.tsv.gz')]; N=collections.Counter(); H=[]
    with Pool(4) as p:
        for n,h in p.imap_unordered(one,fs): N+=n; H+=h
    print(len(fs),'场',dict(N)); [print(x) for x in sorted(H,key=lambda x:x[2])[:12]]
