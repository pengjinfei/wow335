# 泰兰努斯战每场：战斗秒、首领回血总量与次数、最大一次、烙印(69172)点名次数、读条 69629 不洁之力次数
import gzip,glob,re,sys,collections
from multiprocessing import Pool
def one(r):
    H=[];cs=collections.Counter();last=None;bg=None;heal=collections.Counter()
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        d=c[7];t=int(c[0])//1000
        if c[5]=='36658' and d.startswith('unit:pos'):
            m=re.search(r'hp=(\d+)/(\d+).*combat=(\w+)',d); bg=c[2]
            if m and m[3]=='true': H.append((t,int(m[1])))
        if c[1]=='spell' and c[2]==bg: cs[c[4]]+=1
        if d.startswith('heal:') and c[3]==bg: heal[(c[2],c[4])]+=int(c[6])
    up=[(b[1]-a[1],b[0]) for a,b in zip(H,H[1:]) if b[1]>a[1]]
    return r,len(H),sum(x for x,_ in up)//1000,len(up),max(up,default=0),cs.most_common(4),heal.most_common(4)
if __name__=='__main__':
    for g in sys.argv[1:]:
        rs=[r for p in g.split(',') for r in glob.glob(p+'/realm*') if glob.glob(r+'/events.tsv.gz') and 'heroic-pos' in open(r+'/request.json').read()]
        with Pool(6) as p: Z=sorted((z for z in p.map(one,rs) if z[1]),key=lambda z:z[1])
        print(g,'平均回血k',sum(z[2] for z in Z)//len(Z)); [print('  ',*z) for z in Z]
