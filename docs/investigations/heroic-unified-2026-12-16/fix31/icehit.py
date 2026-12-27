# 萨隆矿坑：冰锥命中（70827）每场次数和伤害。用法（批次目录下）：python3 icehit.py '<批次通配,逗号>'...
import gzip,glob,sys
from multiprocessing import Pool
def one(r):
    if 'heroic-pos' not in open(r+'/request.json').read(): return None
    n=d=0
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.split('\t')
        if c[1]=='damage' and c[4]=='70827' and len(c[3])==4: n+=1; d+=int(c[6])
    return n,d/1000
if __name__=='__main__':
    for g in sys.argv[1:]:
        with Pool(4) as p: Z=[z for z in p.map(one,[r for a in g.split(',') for r in glob.glob(a+'/realm*') if glob.glob(r+'/events.tsv.gz')]) if z]
        print(g,len(Z),'场 冰锥命中/场 %.1f 伤害k %.1f'%(sum(z[0] for z in Z)/len(Z),sum(z[1] for z in Z)/len(Z)),[z[0] for z in Z])
