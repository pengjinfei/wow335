import sys,math
sys.path.insert(0,'/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/tools/runlab')
import replay
R='/Users/nowcoder/IdeaProjects/github/wow335/data/world/'
nav=replay.load_nav(R+'mmaps',578,(900,900,1140,1100),330,390)
P=[];a=nav['polys'];i=0
while i<len(a):
    n=a[i];P.append([(a[i+1+3*k]/10,a[i+2+3*k]/10,a[i+3+3*k]/10) for k in range(n)]);i+=1+3*n
def d2(p,poly):
    x,y=p;ins=False;best=9e9;n=len(poly);bz=0
    for k in range(n):
        ax,ay,az=poly[k];bx,by,bzv=poly[(k+1)%n]
        if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax: ins=not ins
        L=(bx-ax)**2+(by-ay)**2;t=max(0,min(1,((x-ax)*(bx-ax)+(y-ay)*(by-ay))/L)) if L else 0
        d=math.hypot(ax+t*(bx-ax)-x,ay+t*(by-ay)-y)
        if d<best: best=d;bz=az+t*(bzv-az)
    return (0 if ins else best),bz
for nm,p in (('掉 hfull783',(1019.13,1006.98)),('掉 lcover60',(1013.73,1009.93)),('掉 lrisk55',(1035.2,998.2)),('掉 hx1',(1035.07,998.27)),('掉 lw3',(1019.31,1008.21)),('掉 hw2',(1020.82,1007.67)),('没掉 停过',(1042.7,994.1)),('没掉 停过',(1041.9,1000.3)),('没掉 停过',(1006.1,1012.8)),('没掉 停过',(1007.6,1012.3)),('坦克停',(977,1030)),('桥中',(1028,1002.1))):
    r=sorted((d2(p,q)[0],d2(p,q)[1]) for q in P)[:2]
    print(nm,p,'最近网格距离 %.2f z=%.1f；次近 %.2f z=%.1f'%(r[0]+r[1]))
xs=[(min(v[0] for v in q),max(v[0] for v in q),min(v[1] for v in q),max(v[1] for v in q),q[0][2]) for q in P if any(1000<v[0]<1050 and 985<v[1]<1020 for v in q)]
print(sorted(xs))
