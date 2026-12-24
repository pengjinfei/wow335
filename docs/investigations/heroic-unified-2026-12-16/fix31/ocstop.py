# 桥上停留点 -> 停留秒数、是否坠落；按 x 分段
import gzip,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(d):
    out=[];pos=collections.defaultdict(list)
    try:
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            p=l.split('\t')
            if len(p)<8 or not p[0].isdigit(): continue
            if int(p[0])>60000: break
            if p[7].startswith('pos:'): pos[p[2]].append((int(p[0]),)+tuple(map(float,p[7][4:].split()[0].split(','))))
    except Exception: return []
    if not any(abs(v[0][1]-1055.9)<3 and abs(v[0][2]-986.9)<3 for v in pos.values()): return []
    for w,v in pos.items():
        i=0
        while i<len(v)-1:
            j=i
            while j+1<len(v) and math.dist(v[j+1][1:3],v[i][1:3])<.3 : j+=1
            t,x,y,z=v[i]
            if j>i and z>355 and 1005<x<1050 and 985<y<1020: out.append((round(x),round(y),round((v[j][0]-t)/1000),min(q[3] for q in v[i:j+1])<350,d[len(D):]))
            i=max(j,i+1)
    return out
if __name__=='__main__':
    ds=glob.glob(D+'*/realm*')
    with ProcessPoolExecutor(8) as ex: R=[r for o in ex.map(one,ds,chunksize=8) for r in o]
    B=collections.defaultdict(list)
    for r in R: B[r[0]//4*4].append(r)
    for b in sorted(B): v=B[b];print('x %d-%d'%(b,b+3),'停留',len(v),'次；最长不掉',max([r[2] for r in v if not r[3]],default=0),'秒；坠落',sum(r[3] for r in v))
