# 斯拉德兰一战：缠绕(29742)出现时刻与被缠的人、存活秒数；外来怪(spawn_id≠0)加入时刻；用时与死亡
import gzip,glob,re,sys
from multiprocessing import Pool
def one(f):
    t0=None;W={};X=[];end=None;dead=[];bid=None
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;d=c[7]
        if 'creature_engage' in d:
            s=re.search(r'spawn_id=(\d+)',d)[1]
            if s=='127042' and t0 is None: t0=t;bid=c[2];continue
            if t0 and s!='0' and not end and c[5]!='29742': X.append((round(t-t0),s,c[3]))
        if t0 is None: continue
        if t-t0>70 or end and t-t0>end+1: break
        if c[5]=='29742' and c[2] not in W: W[c[2]]=[round(t-t0),c[3],None]
        if c[2] in W and 'alive=false' in d and W[c[2]][2] is None: W[c[2]][2]=round(t-t0)
        if c[1]=='death':
            if c[3]==bid: end=round(t-t0)
            if c[3] in W: W[c[3]][2]=round(t-t0)
            if len(c[3])>=4: dead.append(round(t-t0))
    return t0 and ('/'.join(f.split('/')[-3:-1]),end,len(dead),'缠',[f"{a}-{z}" for a,v,z in W.values()],'外来',X)
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/events.tsv.gz')]
    with Pool(6) as p: R=[r for r in p.imap_unordered(one,fs) if r]
    for r in sorted(R,key=lambda r:r[1] or 99): print(*r)
