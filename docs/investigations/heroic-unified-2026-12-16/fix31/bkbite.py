# 黑骑士第三阶段：阶段时长、撕咬次数、单次最大伤害（占满血）、有标记时的伤害、死亡
import sys,glob,gzip,re,collections
from multiprocessing import Pool
def one(r):
    if 'heroic-toc' not in open(r+'/request.json').read(): return None
    B=[];mx={};hp={};dead=[];mk={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='state' and c[7].startswith('resource:hp='):
            a,b=map(int,re.match(r'resource:hp=(\d+)/(\d+)',c[7]).groups()); hp[c[2]]=a; mx[c[2]]=b
        elif c[1]=='state' and c[7].startswith('heal:receiver_hp='): hp[c[3]]=int(re.match(r'heal:receiver_hp=(\d+)',c[7])[1])
        elif c[1]=='state' and c[4] in('67882','67823') and c[7].startswith('aura:on'): mk[c[2]]=t
        elif c[1]=='damage' and c[3] in mx and c[6].isdigit():
            if c[4]=='67875': B.append((t,c[3],int(c[6]),hp.get(c[3],0),mx[c[3]]))
            hp[c[3]]=max(0,hp.get(c[3],0)-int(c[6]))
        elif c[1]=='death' and c[2] in mx: dead.append((t,c[2]))
    if not B: return r[-18:],None
    e=B[-1][0]; big=[(round(t-B[0][0]),v,d,h,round(h/m,2)) for t,v,d,h,m in B if d>7000]
    return r[-18:],round(e-B[0][0]),len({round(b[0]) for b in B}),max(b[2] for b in B),big,[(round(t-B[0][0]),v) for t,v in dead if t>=B[0][0]-5],round(min((b[3]-b[2])/b[4] for b in B),2)
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(g+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with Pool(5) as p:
        for z in p.map(one,rs):
            if z: print(*z)
