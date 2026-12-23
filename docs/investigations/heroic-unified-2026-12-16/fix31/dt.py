# Detour 查询的 Python 移植（findNearestPoly/findPath/findStraightPath/moveAlongSurface/FindSmoothPath），坐标 recast (y,z,x)
import struct,glob,math,heapq
MM='/Users/nowcoder/IdeaProjects/github/wow335/data/world/mmaps/'
F=lambda v: struct.unpack('f',struct.pack('f',v))[0]
def sub(a,b): return [a[i]-b[i] for i in range(3)]
def dist(a,b): return math.dist(a,b)
def lerp(a,b,t): return [F(a[i]+(b[i]-a[i])*t) for i in range(3)]
def ptseg(p,a,b):
    dx,dz=b[0]-a[0],b[2]-a[2];d=dx*dx+dz*dz;t=dx*(p[0]-a[0])+dz*(p[2]-a[2])
    if d>0: t/=d
    t=max(0.,min(1.,t));x=a[0]+t*dx-p[0];z=a[2]+t*dz-p[2];return x*x+z*z,t
def inpoly(p,v):
    c=False;j=len(v)-1
    for i in range(len(v)):
        a,b=v[i],v[j]
        if (a[2]>p[2])!=(b[2]>p[2]) and p[0]<(b[0]-a[0])*(p[2]-a[2])/(b[2]-a[2])+a[0]: c=not c
        j=i
    return c
def triarea(a,b,c): return (c[0]-a[0])*(b[2]-a[2])-(b[0]-a[0])*(c[2]-a[2])
def veq(a,b): return sum((a[i]-b[i])**2 for i in range(3))<(1/16384)**2
def hpt(p,a,b,c):
    v0,v1,v2=sub(c,a),sub(b,a),sub(p,a);den=v0[0]*v1[2]-v0[2]*v1[0]
    if abs(den)<1e-6: return None
    u=v1[2]*v2[0]-v1[0]*v2[2];v=v0[0]*v2[2]-v0[2]*v2[0]
    if den<0: den,u,v=-den,-u,-v
    if u>=0 and v>=0 and u+v<=den: return a[1]+(v0[1]*u+v1[1]*v)/den
class Mesh:
    def __init__(s,mid):
        s.T=[]
        for f in sorted(glob.glob(MM+f'{mid:03d}????.mmtile')):
            b=open(f,'rb').read();o=b.find(struct.pack('<i',ord('D')<<24|ord('N')<<16|ord('A')<<8|ord('V')))
            h=struct.unpack_from('<5iI9i3f6ff',b,o)
            pc,vc,ml,dm,dv,dt,bv,oc,ob=h[6:15];q=o+100
            V=[struct.unpack_from('<3f',b,q+12*i) for i in range(vc)];q+=12*vc
            P=[]
            for i in range(pc):
                r=struct.unpack_from('<I6H6HHBB',b,q+32*i);n=r[14];P.append((r[1:1+n],r[7:7+n],r[13],r[15]&63,r[15]>>6))
            q+=32*pc+16*ml
            D=[struct.unpack_from('<IIBB',b,q+12*i) for i in range(dm)];q+=12*dm
            W=[struct.unpack_from('<3f',b,q+12*i) for i in range(dv)];q+=12*dv
            R=[struct.unpack_from('<4B',b,q+4*i) for i in range(dt)]
            s.T.append(dict(f=f[-15:],x=h[2],y=h[3],V=V,P=P,D=D,W=W,R=R,climb=h[17],bmin=h[18:21],bmax=h[21:24],oc=oc))
        s.L={}
        for ti,t in enumerate(s.T):
            for i,p in enumerate(t['P']):
                if p[4]: s.L[ti,i]=[];continue
                l=[]
                for j in range(len(p[0])-1,-1,-1):
                    n=p[1][j]
                    if n and not n&0x8000: l.insert(0,((ti,n-1),j,255,0,255))
                s.L[ti,i]=l
        E=[(ti,i,j,p[1][j]&255) for ti,t in enumerate(s.T) for i,p in enumerate(t['P']) if not p[4] for j in range(len(p[0])) if p[1][j]&0x8000]
        def slab(a,b,sd):
            k=2 if sd in(0,4) else 0
            return ((a[k],a[1]),(b[k],b[1]),a[2-k]) if a[k]<b[k] else ((b[k],b[1]),(a[k],a[1]),a[2-k])
        G=[(e,)+slab(*s.ev(e[0],e[1],e[2]),e[3]) for e in E]
        for e,a0,a1,ap in G:
            for g,b0,b1,bp in G:
                if g[0]==e[0] or g[3]!=(e[3]+4)&7 or abs(ap-bp)>.01: continue
                t=s.T[e[0]];u=s.T[g[0]];dd={0:(1,0),2:(0,1),4:(-1,0),6:(0,-1)}[e[3]]
                if (u['x']-t['x'],u['y']-t['y'])!=dd: continue
                px=.01;py=u['climb'];mn=max(a0[0]+px,b0[0]+px);mx=min(a1[0]-px,b1[0]-px)
                if mn>mx: continue
                ad=(a1[1]-a0[1])/(a1[0]-a0[0]);bd=(b1[1]-b0[1])/(b1[0]-b0[0]);ak=a0[1]-ad*a0[0];bk=b0[1]-bd*b0[0]
                d0=bd*mn+bk-(ad*mn+ak);d1=bd*mx+bk-(ad*mx+ak)
                if d0*d1>=0 and min(d0*d0,d1*d1)>(py*2)**2: continue
                va,vb=s.ev(e[0],e[1],e[2]);k=2 if e[3] in(0,4) else 0;lo,hi=max(a0[0],b0[0]),min(a1[0],b1[0])
                tn=(lo-va[k])/(vb[k]-va[k]);tx=(hi-va[k])/(vb[k]-va[k])
                if tn>tx: tn,tx=tx,tn
                s.L[e[0],e[1]].insert(0,((g[0],g[1]),e[2],e[3],int(max(0,min(1,tn))*255),int(max(0,min(1,tx))*255)))
    def ev(s,ti,i,j): t=s.T[ti];p=t['P'][i][0];return t['V'][p[j]],t['V'][p[(j+1)%len(p)]]
    def vs(s,r): t=s.T[r[0]];return [t['V'][k] for k in t['P'][r[1]][0]]
    def fl(s,r): return s.T[r[0]]['P'][r[1]][2]
    def tris(s,r):
        t=s.T[r[0]];p=t['P'][r[1]][0];vb,tb,_,tc=t['D'][r[1]]
        for k in range(tc): q=t['R'][tb+k];yield [t['V'][p[c]] if c<len(p) else t['W'][vb+c-len(p)] for c in q[:3]],q
    def height(s,r,p):
        if s.T[r[0]]['P'][r[1]][4] or not inpoly(p,s.vs(r)): return None
        for v,_ in s.tris(r):
            h=hpt(p,*v)
            if h is not None: return h
        return s.edge(r,p,False)[1]
    def edge(s,r,p,bo):
        b=None
        for v,q in s.tris(r):
            for k,j in((0,2),(1,0),(2,1)):
                if bo and not (q[3]>>(j*2))&1: continue
                d,t=ptseg(p,v[j],v[k])
                if b is None or d<b[0]: b=(d,lerp(v[j],v[k],t))
        return b[1]
    def closest(s,r,p):
        h=s.height(r,p)
        return ([p[0],h,p[2]],True) if h is not None else (s.edge(r,p,True),False)
    def bound(s,r,p):
        v=s.vs(r)
        if inpoly(p,v): return list(p)
        b=None
        for i in range(len(v)):
            d,t=ptseg(p,v[i],v[(i+1)%len(v)])
            if b is None or d<b[0]: b=(d,lerp(v[i],v[(i+1)%len(v)],t))
        return b[1]
class Q:
    def __init__(s,m,inc,exc,cost={}): s.m=m;s.i=inc;s.e=exc;s.c=cost
    def ok(s,r): f=s.m.fl(r);return bool(f&s.i) and not f&s.e and not s.m.T[r[0]]['P'][r[1]][4]
    def nearest(s,p,ext):
        b=None;al=[]
        for ti,t in enumerate(s.m.T):
            for i in range(len(t['P'])):
                r=(ti,i)
                if not s.ok(r): continue
                v=s.m.vs(r)
                if any(min(a[k] for a in v)-(.3)>p[k]+ext[k] or max(a[k] for a in v)+.3<p[k]-ext[k] for k in range(3)): continue
                c,o=s.m.closest(r,p);d=max(0,abs(p[1]-c[1])-t['climb'])**2 if o else dist(c,p)**2;al.append((d,r,c,o))
                if b is None or d<b[0]: b=(d,r,c,o)
        s.al=sorted(al);return b
    def poly(s,p):
        for e in((3,5,3),(3,50,3)):
            b=s.nearest(p,e)
            if b: return b[1],dist(b[2],p)
        return None,9e9
    def portal(s,a,b):
        for r,j,sd,lo,hi in s.m.L[a]:
            if r==b:
                x,y=s.m.ev(a[0],a[1],j)
                if sd!=255 and (lo or hi!=255): return lerp(x,y,lo/255),lerp(x,y,hi/255)
                return x,y
    def find(s,a,b,p,q):
        if a==b: return [a]
        N={(a,0):[p,0,dist(p,q)*.999,None]};O=[(dist(p,q)*.999,0,(a,0))];cl=set();n=1;best=((a,0),dist(p,q)*.999)
        while O:
            tot,_,k=heapq.heappop(O)
            if k in cl or tot>N[k][2]: continue
            cl.add(k)
            if k[0]==b: best=(k,0);break
            for r,j,sd,lo,hi in s.m.L[k[0]]:
                if N[k][3] and N[k][3][0]==r or not s.ok(r): continue
                nk=(r,sd>>1 if sd!=255 else 0)
                if nk in N: pos=N[nk][0]
                else: x,y=s.portal(k[0],r);pos=[(x[c]+y[c])*.5 for c in range(3)]
                ar=lambda z:s.c.get(s.m.T[z[0]]['P'][z[1]][3],1.)
                c=N[k][1]+dist(N[k][0],pos)*ar(k[0]);h=dist(pos,q)*.999
                if r==b: c+=dist(pos,q)*ar(r);h=0
                if nk in N and c+h>=N[nk][2]: continue
                N[nk]=[pos,c,c+h,k];cl.discard(nk);n+=1;heapq.heappush(O,(c+h,n,nk))
                if h<best[1]: best=(nk,h)
        o=[];k=best[0]
        while k: o.append(k[0]);k=N[k][3]
        return o[::-1]
    def straight(s,p,q,path,mx):
        out=[]
        def app(v,f,r):
            if out and veq(out[-1][0],v): out[-1]=(v,f,r);return False
            out.append((v,f,r));return len(out)>=mx or f==2
        a=s.m.bound(path[0],p);e=s.m.bound(path[-1],q)
        if app(a,1,path[0]): return out
        if len(path)>1:
            ap=L=R=a;ai=li=ri=0;lr=rr=path[0];i=0
            while i<len(path):
                if i+1<len(path):
                    l,r=s.portal(path[i],path[i+1])
                    if i==0 and ptseg(ap,l,r)[0]<1e-6: i+=1;continue
                else: l=r=e
                nx=path[i+1] if i+1<len(path) else None
                if triarea(ap,R,r)<=0:
                    if veq(ap,R) or triarea(ap,L,r)>0: R=r;rr=nx;ri=i
                    else:
                        ap=L;ai=li
                        if app(ap,0 if lr else 2,lr): return out
                        L=R=ap;ri=li=ai;i=ai+1;continue
                if triarea(ap,L,l)>=0:
                    if veq(ap,L) or triarea(ap,R,l)<0: L=l;lr=nx;li=i
                    else:
                        ap=R;ai=ri
                        if app(ap,0 if rr else 2,rr): return out
                        L=R=ap;li=ri=ai;i=ai+1;continue
                i+=1
        app(e,2,None);return out
    def move(s,a,p,q):
        st=[a];par={a:None};bp=list(p);bd=1e30;bn=None;sp=lerp(p,q,.5);rad=(dist(p,q)/2+.001)**2
        while st:
            c=st.pop(0);v=s.m.vs(c)
            if inpoly(q,v): bn=c;bp=list(q);break
            t=s.m.T[c[0]];ne=t['P'][c[1]][1];n=len(v);j=n-1
            for i in range(n):
                z=[]
                if ne[j]&0x8000: z=[r for r,e,*_ in s.m.L[c] if e==j and s.ok(r)][:8]
                elif ne[j] and s.ok((c[0],ne[j]-1)): z=[(c[0],ne[j]-1)]
                if not z:
                    d,ts=ptseg(q,v[j],v[i])
                    if d<bd: bp=lerp(v[j],v[i],ts);bd=d;bn=c
                else:
                    for r in z:
                        if r in par or ptseg(sp,v[j],v[i])[0]>rad: continue
                        par[r]=c;st.append(r)
                j=i
        vis=[];k=bn
        while k: vis.append(k);k=par[k]
        return bp,vis[::-1][:16]
    def steer(s,p,q,path,md):
        for v,f,r in s.straight(p,q,path,3):
            if f==4 or not ((v[0]-p[0])**2+(v[2]-p[2])**2<md*md and abs(p[1]-v[1])<1000): return [v[0],p[1],v[2]],f,r
    def smooth(s,p,q,path,mx=512,normal=True,log=None):
        ir=lambda a,b,r,h:(a[0]-b[0])**2+(a[2]-b[2])**2<r*r and abs(a[1]-b[1])<h
        po=list(path)
        it,tg=(s.m.bound(po[0],p),s.m.bound(po[-1],q)) if len(po)>1 else (list(p),list(q))
        out=[it]
        while po and len(out)<mx:
            z=s.steer(it,tg,po,.3)
            if not z: 
                if log is not None: log.append(('no steer',it,po[:3]))
                break
            sp,f,_=z;end=f&2;d=sub(sp,it);ln=math.sqrt(sum(x*x for x in d))
            ln=1. if end and ln<4 else 4/ln
            mt=[F(it[i]+d[i]*ln) for i in range(3)];res,vis=s.move(po[0],it,mt)
            if len(po)>1 and len(vis)==1 and normal and ir(it,res,.3,1) and not(end and ir(res,sp,.3,1)):
                c=s.steer(it,tg,po,.001)
                if c and c[1]==0 and ir(it,c[0],.3,1): res,vis=s.move(po[0],it,c[0]);end=0
            fp=fv=-1
            for i in range(len(po)-1,-1,-1):
                if po[i] in vis: fp=i;fv=vis.index(po[i]);break
            if fp>=0: po=vis[fv:][::-1]+po[fp+1:]
            h=s.m.height(po[0],res)
            if h is not None: res[1]=h
            res[1]=F(res[1]+.5);it=res
            if end and ir(it,sp,.3,1): out.append(tg);break
            out.append(it)
        return out
    def calc(s,a,b):
        p=[a[1],a[2],a[0]];q=[b[1],b[2],b[0]];sr,sd=s.poly(p);er,ed=s.poly(q)
        if not sr or not er: return dict(type='NOPATH(no poly)',sp=sr,ep=er)
        path=s.find(sr,er,p,q)[:512];inc=path[-1]!=er
        lg=[];o=s.smooth(p,q,path,normal=not inc,log=lg)
        ty='INCOMPLETE' if inc else 'NORMAL'
        if (len(path)==1 or (not inc and (p[0]-q[0])**2+(p[2]-q[2])**2<.09)) and len(o)==1: o.append(q)
        elif len(o)<2: ty+='|NOPATH'
        elif len(o)>=512: ty='SHORTCUT|NOPATH(loop)'
        w=lambda v:tuple(round(x,2) for x in(v[2],v[0],v[1]))
        return dict(type=ty,sp=sr,sd=round(sd,2),ep=er,ed=round(ed,2),n=len(path),pts=len(o),path=path,out=[w(v) for v in o],end=w(o[-1]),log=[(x[0],w(x[1]),x[2]) for x in lg])
MOB=(27,0);MOBL=(17,0);BOT=(9,22)
