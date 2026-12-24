# 战斗中治疗离坦克 >40 码连续 ≥5 秒：每副本段数/秒数，以及期间坦克掉血
import glob,gzip,re,sys,collections,math
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try: m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read())[1]
    except OSError: return []
    P={};T=H=None;tc=False;hp=0;st=None;o=[];last=0
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8 or f[1]!='state': continue
        t=int(f[0])/1000;s=f[7]
        if s.startswith('pos:') and s[4]!='=': P[f[2]]=tuple(map(float,s[4:].split()[0].split(',')[:3]))
        elif s.startswith('heal_actions'): H=f[2]
        elif s.startswith('tank_state'):
            T=f[2];tc='combat=true alive=true' in s and 'victim=0 ' not in s;hp=int(re.search(r'hp=(\d+)',s)[1])
            d=math.dist(P[T],P[H]) if T in P and H in P else 0
            if tc and d>40:
                if st is None: st=[t,hp,hp,d]
                st[2]=min(st[2],hp);st[3]=max(st[3],d);last=t
            elif st:
                if last-st[0]>=5: o.append((m,'/'.join(r.split('/')[-3:-1]),round(st[0]),round(last-st[0]),st[1],st[2],round(st[3])))
                st=None
    return o
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(6) as p: o=[x for z in p.map(j,rs) for x in z]
    c=collections.Counter();q=collections.Counter()
    for x in o:c[x[0]]+=1;q[x[0]]+=x[3]
    print(len(rs),'场',len(o),'段',{k:(v,q[k]) for k,v in c.most_common()});[print(x) for x in sorted(o,key=lambda x:x[5])[:14]]
