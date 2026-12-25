# 矿坑：伏击里冰骸寒冰箭(70277)打非坦克的次数/伤害/死亡；泰兰努斯冰片(69628)每人受伤与死亡。用法 posheal.py <批次>...
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try:
        if 'heroic-pos-run' not in open(r+'request.json').read(): return None
    except OSError: return None
    T=H=None;D=[];K=[]
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        t=int(f[0])/1000;s=f[7]
        if s.startswith('tank_state') : T=f[2]
        elif s.startswith('heal_actions'): H=f[2]
        elif f[1]=='damage' and f[4] in('70277','69628','69646'): D.append((t,f[3],f[4],int(f[6])))
        elif f[1]=='death': K.append((t,f[2],f[5]))
    fb=[x for x in D if x[2]=='70277'];ic=[x for x in D if x[2]!='70277']
    return ('/'.join(r.split('/')[-3:-1]),sum(x[1]==H for x in fb),sum(x[1]==T for x in fb),len(fb),sum(x[3] for x in fb if x[1]==H),
            sum(x[3] for x in ic if x[1]==H),sum(x[3] for x in ic if x[1] not in(H,T)),[(round(t),'治' if v==H else '坦' if v==T else 'D',any(abs(t-x[0])<1 and x[1]==v for x in fb) and '寒冰箭' or any(abs(t-x[0])<2 and x[1]==v for x in ic) and '冰片' or '') for t,v,_ in K])
if __name__=='__main__':
    rs=sorted({r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')})
    with ProcessPoolExecutor(8) as p: z=[x for x in p.map(j,rs) if x]
    print(len(z),'场 | 治疗挨箭 坦克挨箭 总箭 治疗箭伤 | 治疗冰片伤 输出冰片伤 | 死亡')
    for x in z: print(*x)
