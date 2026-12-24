# 塔达拉姆拥抱(59513)：受害者、跳数、8秒内直接打首领的伤害、是否死。参数=批次目录
import glob,gzip,re,sys
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try:
        if 'heroic-ak-run' not in open(r+'request.json').read(): return []
    except OSError: return []
    b=None;E=[];D=[];dead=[];P={}
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        t=int(f[0])/1000
        if f[1]=='damage' and f[4]=='59513': 
            if E and E[-1][0]==f[3] and t-E[-1][2]<4: E[-1][2]=t;E[-1][3]+=1
            else: E.append([f[3],t,t,1,f[2],{k:v[1] for k,v in P.items() if t-v[0]<2.5}])
        elif f[1]=='damage': D.append((t,f[3],int(f[6]) if f[6].isdigit() else 0))
        elif f[1]=='death': dead.append((t,f[3] if f[3]!='0' else f[2],l.strip()[:80]))
        elif f[1]=='state' and f[7].startswith('pos:'): P[f[2]]=(t,tuple(map(float,f[7][4:].split()[0].split(',')[:2])))
    o=[]
    for v,a,z,n,bs,pos in E:
        me=pos.get(v); ds=sorted(round(((p[0]-me[0])**2+(p[1]-me[1])**2)**.5) for k,p in pos.items() if k!=v) if me else []
        o.append(('/'.join(r.split('/')[-3:-1]),v,round(a),n,round(sum(x[2] for x in D if x[1]==bs and a-2<=x[0]<=z)/1000),ds,'死' if any(z-1<=x[0]<=z+3 for x in dead) else ''))
    return o
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(6) as p: o=[x for z in p.map(j,rs) for x in z]
    print(len(o),'次');[print(x) for x in sorted(o,key=lambda x:-x[3])[:40]]
