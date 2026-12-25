# 安卡赫特 560 组(131871/131878/131887/131898)：第一次进战斗的时刻、第一目标、距离、纳多克斯(131952/29309)死后多久
import gzip,glob,re,sys
from multiprocessing import Pool
W={'131871','131878','131887','131898'}
def one(f):
    dead=None; e=None; hp={}; g=None
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000; d=c[7]
        if t>1500: break
        if c[5]=='29309' and 'alive=false' in d and dead is None: dead=t
        m=re.search(r'creature_engage:victim=(\w+) dist=([\d.]+).*?spawn_id=(\d+)',d)
        if m and m[3] in W and e is None: e=(t,m[1][-6:-4],m[2])
    return ('/'.join(f.split('/')[-3:-1]),e,dead)
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/events.tsv.gz')]
    fs=[f for f in fs if b'ak-run' in gzip.open(f).read(3000000) ] if 0 else fs
    with Pool(4) as p: R=[x for x in p.imap(one,fs,4) if x[1]]
    print(len(R)); from collections import Counter
    print(Counter(x[1][1] for x in R))
    for n,e,d in R: 
        if e[1]!='an': print(n,round(e[0]),e[1:],'首领死后',None if d is None else round(e[0]-d))
