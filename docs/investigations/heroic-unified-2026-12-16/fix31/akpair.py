# 安卡赫特 1721 组（spawn guid 见下）与 1745 组：各自进战斗/死光的时刻，重叠秒数，坦克最低血
import glob,gzip,re,sys,math
from concurrent.futures import ProcessPoolExecutor
def job(r):
    if 'heroic-ak' not in open(r+'/request.json').read(): return
    tank=next(re.search(r'Low: (\d+)',open(f).read())[1] for f in glob.glob(r+'/rosters/*slot-*.tsv') if 'paladin_prot' in open(f).read())
    A={};B={};hp=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[7].startswith('unit:'):
            m=re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+).*?alive=(\w+) combat=(\w+)',c[7])
            if not m: continue
            x,y=float(m[1]),float(m[2])
            if c[2] not in A and c[2] not in B and m[5]=='false':
                if math.dist((x,y),(417,-802))<9: A[c[2]]=[None,None,c[5]]
                elif math.dist((x,y),(405.5,-780.5))<9: B[c[2]]=[None,None,c[5]]
            for G in(A,B):
                if c[2] in G:
                    if m[5]=='true' and G[c[2]][0] is None: G[c[2]][0]=t
                    if m[4]=='false' and G[c[2]][1] is None and G[c[2]][0]: G[c[2]][1]=t
        elif c[2]==tank and c[7].startswith('resource:hp='):
            m=re.match(r'resource:hp=(\d+)/(\d+)',c[7]); hp.append((t,int(m[1])/int(m[2])))
    a=[v for v in A.values() if v[0]]; b=[v for v in B.values() if v[0]]
    if not a or not b: return r.split('/')[-2]+'/'+r[-6:],'缺',len(A),len(B)
    s=min(v[0] for v in a); e=max(v[1] or v[0] for v in a); bs=min(v[0] for v in b); be=max(v[1] or v[0] for v in b)
    lo=min((h for t,h in hp if s<=t<=be),default=1)
    return r.split('/')[-2]+'/'+r[-6:],len(a),len(b),round(s),round(e),round(bs),round(be),f'重叠{max(0,e-bs):.0f}',f'坦克最低{lo:.0%}'
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with ProcessPoolExecutor(5) as e:
        for x in e.map(job,rs):
            if x: print(*x)
