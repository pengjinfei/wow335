# 起身后：盗贼离首领连续 >10 码的最长秒数、远程连续 >30 码最长秒数；二阶段用时；全场倒地段 follow 次数（取两次输出之间最长的动作空档）
import gzip,re,sys,glob,math,collections
from multiprocessing import Pool
from ingv import U,A,OFF
def one(r):
    b=[];pos=collections.defaultdict(dict);down=up=end=None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;m=U.match(c[7])
        if m and c[5]=='23954':
            h=int(m[4]);b.append((t,float(m[1]),float(m[2])))
            if h<=1 and not down: down=t
            if down and not up and h>1: up=t
            if m[6]=='false' and not end: end=t
        if c[7].startswith('pos:') and len(c[2])==4: x=c[7][4:].split(',');pos[c[2]][round(t)]=(float(x[0]),float(x[1]))
    end=end or b[-1][0];o={}
    for k,lim in(('1053',10),('1052',30),('1054',30),('1055',30)):
        run=mx=0
        for t,x,y in b:
            if up+4<=t<=end and round(t) in pos[k]:
                run=run+1 if math.dist(pos[k][round(t)],(x,y))>lim else 0;mx=max(mx,run)
        o[k]=mx
    # 日志：最后一段"全队无输出"的最长行段内 follow OK，与其后的 follow OK（坦克除外）
    acts=[]
    for l in gzip.open(r+'/Playerbots.txt.gz','rt',errors='replace'):
        if l.startswith('Ingvar diagnostic: ranged-clearance') or l.startswith('Ingvar diagnostic: contact-cl'): acts.append(('I','')) 
        m=A.match(l)
        if m: acts.append((m[1][-2],m[2]))
    s=next((i for i,a in enumerate(acts) if a[0]=='I'),0); z=acts[s:]
    off=[0]+[i for i,a in enumerate(z) if a[1] in OFF]+[len(z)]
    return r,round(end-up-4),o,sum(a[1]=='follow' and a[0]!='a' for a in z)
if __name__=='__main__':
    with Pool(6) as p:
        for x in p.map(one,sorted(g for b in sys.argv[1:] for g in glob.glob(b+'/realm*'))): print(x[0],'二阶段秒',x[1],'最长掉队秒',x[2],'首领战起到本末 follow',x[3])
