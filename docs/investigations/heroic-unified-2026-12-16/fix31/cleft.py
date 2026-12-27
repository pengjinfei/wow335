# 矿坑坦克在 (1030.2,-110.5) 2 码内：停留秒、最低血比、期间坦克受到的治疗次数、牧师“够不着”次数
import sys,glob,gzip,re
from multiprocessing import Pool
def one(r):
    if 'heroic-pos' not in open(r+'/request.json').read(): return None
    Q={};T=None;P=[];hp=[];H=[];F=[]
    import collections;C=collections.Counter();L=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='spell' and c[4] in('48952','53595'): C[c[2]]+=1
        elif c[1]=='state' and c[7].startswith('pos:'):
            x,y,z=map(float,c[7][4:].split(',')); 
            if abs(x-1030.2)<2 and abs(y+110.5)<2: P.append((t,c[2],round(z,1),round(x,1),round(y,1)))
        elif c[1]=='state' and c[7].startswith('resource:hp='): hp.append((t,c[2],eval(re.match(r'resource:hp=(\d+/\d+)',c[7])[1])))
        elif c[1]=='state' and c[7].startswith('heal:'): H.append((t,c[3]))
        elif c[1]=='state' and c[7].startswith('heal_actions') and 'reach party member to heal - FAILED' in c[7]: F.append(t)
    if not C: return None
    k=C.most_common(1)[0][0]; p=[x for x in P if x[1]==k]
    if not p: return r[-18:],0
    a,b=p[0][0],p[-1][0]; hi=[x for x in p if x[2]>628.8]
    return r[-18:],len(p),'高处',len(hi),'z',sorted({x[2] for x in p})[:6],'最低',round(min([v for t,u,v in hp if u==k and a<=t<=b] or [9]),2),'坦受治疗',sum(u==k and a<=t<=b for t,u in H),'够不着',sum(a<=t<=b for t in F),round(a),round(b)
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(g+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with Pool(5) as p:
        for z in p.map(one,rs):
            if z: print(*z)
