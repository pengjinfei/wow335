# 二阶段每次跌破 40%：时刻、当时牧师蓝%、牧师蓝首次 <60% 的时刻、低于 50% 持续秒
import gzip,glob,re,sys
from multiprocessing import Pool
R=re.compile(r'resource:hp=(\d+)/(\d+) power_type=(\d) power=(\d+)/(\d+)');U=re.compile(r'unit:.* hp=(\d+)/\d+ alive=(\w+)')
def one(r):
    d=u=e=None;mana=[];hp={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;m=U.match(c[7])
        if m and c[5]=='23954':
            h=int(m[1])
            if h<=1 and not d: d=t;m0=mana[-1][1]
            elif d and not u and h>1: u=t+4
            if u and m[2]=='false': e=t;break
        m=R.match(c[7])
        if m:
            if c[2]=='1052': mana.append((t,100*int(m[4])/int(m[5])))
            if u: hp.setdefault(c[2],[]).append((round(t-u),100*int(m[1])/int(m[2])))
    e=e or t
    M={round(t-u):v for t,v in mana if t>=u-1}
    o=[]
    for k,s in sorted(hp.items()):
        lo=min(s,key=lambda x:x[1])
        if lo[1]<42: o.append((k,f'{lo[1]:.0f}%@{lo[0]}s 蓝{M.get(lo[0],-1):.0f}% <50%共{sum(v<50 for _,v in s)}秒'))
    return r,f'倒地时蓝{m0:.0f}% 起身时蓝{M.get(0,-1):.0f}% 首次<60%@{next((t for t,v in sorted(M.items()) if v<60),"-")} 结束{e-u:.0f}s 末蓝{M[max(M)]:.0f}%',o
if __name__=='__main__':
    with Pool(6) as p:
        for x in p.map(one,sorted(g for b in sys.argv[1:] for g in glob.glob(b+'/realm*'))): print(*x)
