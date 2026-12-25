# 第二组（1745）第一只进战斗的那一秒：是哪只、它的目标、离它最近的队员和距离、坦克离它多远、离第一组活着的怪多远
import glob,gzip,re,sys,math,collections
from concurrent.futures import ProcessPoolExecutor
def job(r):
    if 'heroic-ak' not in open(r+'/request.json').read(): return
    team={}
    for f in glob.glob(r+'/rosters/*slot-*.tsv'):
        s=open(f).read(); team[re.search(r'Low: (\d+)',s)[1]]=re.search(r'spec\t(\w+)',s)[1].split('_')[0]
    P={};U={};home={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[7].startswith('pos:') and c[2] in team: P[c[2]]=[float(x) for x in c[7][4:].split()[0].split(',')[:2]]
        elif c[7].startswith('unit:'):
            m=re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+).*?alive=(\w+) combat=(\w+)',c[7])
            if not m: continue
            p=(float(m[1]),float(m[2])); 
            if c[2] not in home and m[5]=='false' and t>1500 and math.dist(p,(405.5,-780.5))<9: home[c[2]]=p
            U[c[2]]=(p,m[4]=='true' and m[5]=='true',c[5],t)
            if c[2] in home and m[5]=='true':
                q=home[c[2]]
                near=sorted((round(math.dist(P[g],q)),s) for g,s in team.items() if g in P)
                first=sorted((round(math.dist(u[0],q)),u[2]) for k,u in U.items() if u[1] and k not in home and t-u[3]<3)
                return r.split('/')[-2]+'/'+r[-6:],round(t),c[5],'打',team.get(c[3],c[3]),near[:3],'坦',next(d for d,s in near if s=='paladin'),'第一组活着的',first[:3]
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with ProcessPoolExecutor(5) as e:
        R=[x for x in e.map(job,rs) if x]
    for x in R: print(*x)
    print(collections.Counter((x[4],x[2]) for x in R).most_common(12))
    print('最近的人',collections.Counter(x[5][0][1] for x in R))
