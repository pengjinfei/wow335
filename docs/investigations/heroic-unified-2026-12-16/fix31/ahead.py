# 脱战中，非坦克队员因走近惊醒没开的怪：此刻他比坦克离怪更近、且之前 2 秒没对任何怪出手
import gzip,glob,re,sys,collections,math
from multiprocessing import Pool
def one(f):
    run='/'.join(f.split('/')[-3:-1]); tb=None; last=-99; pos=collections.defaultdict(dict); lastdo=collections.defaultdict(lambda:-99); out=[]; deaths=[]; mapid=None
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000; d=c[7]
        if d.startswith('tank_state:'):
            tb=c[2]
            if 'combat=true' in d: last=t
        elif d.startswith('pos:'): pos[c[2]][int(t)]=tuple(map(float,d[4:].split(',')))
        if c[1]=='damage' and len(c[2])>=4: lastdo[c[2]]=t; last=t
        if c[1]=='death': deaths.append((t,c[3],c[2]))
        m=re.search(r'creature_engage:victim=(\w+).*?victim_dist=([\d.]+) pos=([-\d.,]+).*?spawn_id=(\d+)',d)
        if m and m[4]!='0':
            if c[3]!=tb and tb and t-last>2.5 and float(m[2])<22:
                v=c[3]; s=int(t); q=tuple(map(float,m[3].split(',')))
                p=pos[v].get(s) or pos[v].get(s-1); k=pos[tb].get(s) or pos[tb].get(s-1); o=pos[v].get(s-3)
                if p and k and t-lastdo[v]>2:
                    dv,dk=math.dist(p,q),math.dist(k,q)
                    out.append([run,round(t),v,round(dv,1),round(dk,1),round(math.dist(p,k),1),round(math.dist(p,o)) if o else None,m[4],''])
            last=t+4
    for x in out:
        if any(x[1]<=a<=x[1]+12 for a,_,_ in deaths): x[8]='死'
    return out
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/events.tsv.gz')]
    with Pool(4) as p: R=[x for y in p.imap_unordered(one,fs,2) for x in y]
    A=[x for x in R if x[3]<x[4]-0.5]
    near=[x for x in A if x[4]<30 and x[5]<=12]
    print(len(fs),'场；脱战走近惊醒',len(R),'；比坦克更靠前',len(A),'；其中坦克就在 12 码内、离怪 <30',len(near),'；随后 12 秒内有人死',sum(x[8]!='' for x in near))
    print(collections.Counter(x[7] for x in near).most_common(25))
    for x in sorted(near): print(*x)
