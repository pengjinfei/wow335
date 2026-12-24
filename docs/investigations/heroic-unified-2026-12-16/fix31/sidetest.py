# 选边自检：绕行方向与绕后不再穿过出生点
import math,random
C=8.0
def near(p,s,o):
    dx,dy=s[0]-p[0],s[1]-p[1];l=dx*dx+dy*dy;t=max(0,min(1,((o[0]-p[0])*dx+(o[1]-p[1])*dy)/l));return math.hypot(p[0]+t*dx-o[0],p[1]+t*dy-o[1])
bad=0;n=0;mx=0;worst=9
for _ in range(200000):
    o=(0,0);w=random.uniform(-3.14,3.14);a,d=random.choice([(math.pi,20),(math.pi/4,30),(-math.pi/4,30)]);s=(d*math.cos(w+a),d*math.sin(w+a))
    r=random.uniform(8.01,35);q=random.uniform(-3.14,3.14);p=(r*math.cos(q),r*math.sin(q))
    if near(p,s,o)>=C: continue
    n+=1;L=0;k=0
    while near(p,s,o)<C and k<40:
        al=math.atan2(s[1]-p[1],s[0]-p[0]);sd=math.pi/2 if math.sin(al-math.atan2(-p[1],-p[0]))>=0 else -math.pi/2
        v=(12*math.cos(al+sd),12*math.sin(al+sd));D=math.dist(p,v)
        if D<=3: bad+=1;break
        st=min(1.8,D);p=(p[0]+(v[0]-p[0])/D*st,p[1]+(v[1]-p[1])/D*st);L+=st;k+=1;worst=min(worst,math.hypot(*p))
    mx=max(mx,k)
    if k>=40: bad+=1
print('要绕',n,'卡住',bad,'最多tick',mx,'途中离出生点最近 %.1f'%worst)
