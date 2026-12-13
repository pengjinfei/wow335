import sys,glob,struct,math,heapq
sys.path.insert(0,"tools/runlab")
import replay as R
MM="data/world/mmaps"; MAP=574
A=tuple(map(float,sys.argv[1].split(","))); B=tuple(map(float,sys.argv[2].split(",")))
polys=[]  # (tile, idx, pts, neis)
for path in sorted(glob.glob(f"{MM}/{MAP:03d}????.mmtile")):
    b=open(path,"rb").read()
    h=struct.unpack_from("<5iI9i3f3f3ff",b,R.MMTILE_HEADER)
    npoly,nvert=h[6],h[7]; bmin,bmax=h[18:21],h[21:24]
    if not (bmin[2]<=A[0]<=bmax[2] and bmin[0]<=A[1]<=bmax[0]): continue
    vo=R.MMTILE_HEADER+R.DT_HEADER
    verts=struct.unpack_from(f"<{nvert*3}f",b,vo); po=vo+nvert*12
    for i in range(npoly):
        rec=struct.unpack_from("<I6H6HHBB",b,po+i*R.DT_POLY)
        vc,at=rec[14],rec[15]
        pts=[(verts[v*3+2],verts[v*3],verts[v*3+1]) for v in rec[1:1+vc]]
        polys.append((path,i,pts,rec[7:7+vc],at>>6))
    print("tile",path,npoly)
def inside(p,pts):
    x,y=p[0],p[1]; c=False
    for k in range(len(pts)):
        (x1,y1,_),(x2,y2,_)=pts[k],pts[k-1]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def find(p):
    best=None
    for j,(t,i,pts,n,off) in enumerate(polys):
        if off: continue
        if inside(p,pts):
            z=sum(q[2] for q in pts)/len(pts)
            if best is None or abs(z-p[2])<best[0]: best=(abs(z-p[2]),j)
    return best[1] if best else None
cen=[(sum(q[0] for q in p[2])/len(p[2]),sum(q[1] for q in p[2])/len(p[2]),sum(q[2] for q in p[2])/len(p[2])) for p in polys]
a,bb=find(A),find(B); print("polyA",a,cen[a] if a is not None else None,"polyB",bb,cen[bb] if bb is not None else None)
dist={a:0};prev={};pq=[(0,a)]
while pq:
    d,u=heapq.heappop(pq)
    if u==bb: break
    if d>dist[u]: continue
    for n in polys[u][3]:
        if n==0 or n&0x8000: continue
        v=n-1
        nd=d+math.dist(cen[u],cen[v])
        if nd<dist.get(v,1e9): dist[v]=nd;prev[v]=u;heapq.heappush(pq,(nd,v))
if bb in dist:
    p=[bb]
    while p[-1]!=a: p.append(prev[p[-1]])
    print("path len(centroids)=%.1f straight=%.1f"%(dist[bb],math.dist(A[:2],B[:2])))
    for j in reversed(p): print("  %.1f,%.1f,%.1f"%cen[j])
else: print("NO PATH within tile")
print("--- polys whose xy contains or near A/B (z):")
for P in (A,B):
    out=[]
    for j,(t,i,pts,n,off) in enumerate(polys):
        if inside(P,pts): out.append(round(cen[j][2],1))
    print(P, sorted(out))
