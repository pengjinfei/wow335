# 每次开打（全队 8 秒没有任何伤害后的第一次交手）：坦克、各输出首次打出伤害比开打晚几秒；开打后 5 秒内输出伤害占比。用法（批次目录下）：python3 firsthit.py '<批次通配>'...
import gzip,glob,sys,collections,statistics as S
from multiprocessing import Pool
CL={'48666':'贼','49238':'萨','49271':'萨','42833':'法','42891':'法','53007':'牧','48066':'牧','48827':'坦','53595':'坦'}
def one(r):
    E=[];cl={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        if c[1]=='spell' and len(c[2])==4 and c[4] in CL: cl.setdefault(c[2],CL[c[4]])
        elif c[1]=='damage' and (len(c[2])==4)!=(len(c[3])==4) and c[6].isdigit(): E.append((int(c[0])/1000,c[2],c[3],int(c[6])))
    out=[];last=-99;f=None
    for t,a,b,d in E:
        if t-last>8:
            if f: out.append(f)
            f={'t0':t,'first':{},'dm':collections.Counter()}
        last=t
        if len(a)==4 and a in cl:
            f['first'].setdefault(cl[a],t-f['t0'])
            if t-f['t0']<=5: f['dm'][cl[a]]+=d
    if f: out.append(f)
    return out
if __name__=='__main__':
    for g in sys.argv[1:]:
        rs=[r for p in g.split(',') for r in glob.glob(p+'/realm*') if glob.glob(r+'/events.tsv.gz')]
        with Pool(7) as p: Z=[f for q in p.map(one,rs) for f in q]
        print(g,len(rs),'场 开打',len(Z),' '.join('%s 首次出手 %.1f/%.1f'%(k,S.median(x),sorted(x)[len(x)//4]) for k in '坦贼萨法' for x in [[f['first'][k] for f in Z if k in f['first']]]),'| 5 秒内伤害k',' '.join('%s %.1f'%(k,sum(f['dm'][k] for f in Z)/len(Z)/1000) for k in '坦贼萨法'))
