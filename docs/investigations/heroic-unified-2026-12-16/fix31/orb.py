import glob,gzip,sys,collections
from multiprocessing import Pool
def one(r):
    t0=None;D=[];B=[];last=0;comb={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if '"' in c[7]: pass
        if c[1]=='damage' and c[4]=='50759' and len(c[3])==4: B.append((t,c[3],int(c[6]) if c[6].isdigit() else 0))
        if c[7].startswith('resource:') and 'in_combat=' in c[7] and len(c[2])==4: comb.setdefault(c[2],[]).append((t,'in_combat=true' in c[7]))
        if c[1]=='death' and len(c[2])==4: D.append((t,c[2]))
    if not B: return None
    a=collections.Counter()
    for t,v,d in B:
        s=[x for x in comb.get(v,[]) if x[0]<=t]; k='战中' if s and s[-1][1] else '脱战'
        a[k]+=1; a[k+'伤']+=d
    a['死']=sum(any(v==dv and 0<=dt-t<1 for t,v,_ in B) for dt,dv in D); a['场']=1; a['有脱战']=a['脱战']>0
    return r,a
if __name__=='__main__':
    with Pool(5) as p: Z=[x for x in p.map(one,[r for g in sys.argv[1:] for r in glob.glob(g)]) if x]
    print(sum((a for _,a in Z),collections.Counter())); print([r for r,a in Z if a['死']])
