# 用现场数据复算拐弯路：牧师 (1033.3,142.8)、坦克 (1009.1,186.9)、当时的冰片
import math
P=[(1026.19,176.89),(1019.68,152.84),(1028.44,152.22),(1031.08,165.74),(1031.49,169.74),(1032.03,157.76),(1029.92,157.42)]
b=(1033.3,142.8);c=(1009.1,186.9);clear=10.5;reach=36.0
def cr(f,t):
    if any(math.dist(p,t)<clear for p in P): return -1
    n=0
    for p in P:
        if math.dist(p,b)<10: continue
        s=(t[0]-f[0],t[1]-f[1]);k=max(0,min(1,((p[0]-f[0])*s[0]+(p[1]-f[1])*s[1])/max(s[0]**2+s[1]**2,.01)))
        n+=math.dist(p,(f[0]+k*s[0],f[1]+k*s[1]))<clear
    return n
st=[]
for r in(reach,reach-6,reach-12):
    for i in range(-12,13):
        a=math.atan2(b[1]-c[1],b[0]-c[0])+i*math.pi/12;t=(c[0]+r*math.cos(a),c[1]+r*math.sin(a));k=cr(b,t)
        if k>=0: st.append((k,round(math.dist(b,t),1),tuple(round(v,1) for v in t)))
print('直线最好',sorted(st)[:2])
o=[]
for d in(8,14,20,26):
    for i in range(16):
        a=i*math.pi/8;q=(b[0]+d*math.cos(a),b[1]+d*math.sin(a));L=max(0,math.dist(q,c)-reach);g=math.atan2(q[1]-c[1],q[0]-c[0]);e=(q[0]-L*math.cos(g),q[1]-L*math.sin(g))
        if cr(b,q)==0 and cr(q,e)==0: o.append((round(d+L,1),tuple(round(v,1) for v in q),tuple(round(v,1) for v in e)))
print('拐弯最好',sorted(o)[:3])
