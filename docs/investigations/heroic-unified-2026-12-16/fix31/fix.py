import dt,math
m=dt.Mesh(601);B=dt.Q(m,*dt.BOT,{8:5.});M=dt.Q(m,*dt.MOB)
A=(536.90,491.37,289.60);C=(536.68,486.62,289.84)
def st(q,a,b):
    p=[a[1],a[2],a[0]];e=[b[1],b[2],b[0]];path=q.find(q.poly(p)[0],q.poly(e)[0],p,e);s=q.straight(p,e,path,512)
    o=[];  # 加上每条多边形边的交点（ALL_CROSSINGS）
    for u,v in zip(s,s[1:]):
        o.append(u[0])
        for x,y in zip(path,path[1:]):
            l,r=q.portal(x,y);d=(v[0][0]-u[0][0])*(r[2]-l[2])-(v[0][2]-u[0][2])*(r[0]-l[0])
            if abs(d)<1e-9: continue
            t=((l[0]-u[0][0])*(r[2]-l[2])-(l[2]-u[0][2])*(r[0]-l[0]))/d;w=((l[0]-u[0][0])*(v[0][2]-u[0][2])-(l[2]-u[0][2])*(v[0][0]-u[0][0]))/d
            if 0<t<1 and -1e-6<=w<=1+1e-6: o.append(dt.lerp(l,r,w))
    o.append(s[-1][0]);return [tuple(round(z,2) for z in(v[2],v[0],v[1])) for v in o],[m.fl(r) for r in path]
for n,a in(('卡住点',(534.59,517.20,290.57)),('534.4',(534.4,516.6,290.6))):
    for t in(A,C): print(n,'坦克→怪',*st(B,a,t));print(n,'怪→坦克',*st(M,t,a))
print('候选集合点 r=0.5：总数, 坦克→102, 102→坦克, 坦克→100, 100→坦克 循环数')
for c in((534.59,517.2,290.57),(534.8,517.3,290.5),(535.7,514.9,290.4),(535.15,510.89,290.53),(537,513,290.3),(537.5,516,290.0),(538,520,289.6),(533.8,525.7,289.7)):
    T=[0]*5
    for i in range(-5,6,1):
        for j in range(-5,6,1):
            p=(c[0]+i*.1,c[1]+j*.1,c[2]);T[0]+=1
            for k,(q,x,y) in enumerate(((B,p,A),(M,A,p),(B,p,C),(M,C,p))): T[k+1]+='loop' in q.calc(x,y)['type']
    print(c,T,flush=True)
