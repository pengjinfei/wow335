# 牧师驱散（988 驱散魔法、528/552 疾病）出手时，队里最低血量是多少；驱散后 3 秒内有没有人死
import gzip,glob,re,sys,collections
from multiprocessing import Pool
DIS={'988','527','528','552'}
def one(r):
    hp={};mx={};pr=collections.Counter();C=[];dead=[];tgt=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='state' and c[7].startswith('resource:hp='):
            a,b=re.match(r'resource:hp=(\d+)/(\d+)',c[7]).groups(); hp[c[2]]=int(a); mx[c[2]]=int(b)
        elif c[1]=='state' and c[7].startswith('heal:receiver_hp='):
            a=re.match(r'heal:receiver_hp=(\d+)',c[7]).group(1); hp[c[3]]=int(a)
        elif c[1]=='damage' and c[3] in hp: hp[c[3]]=max(0,hp[c[3]]-int(c[6]))
        elif c[1]=='death' and c[2] in mx: dead.append((t,c[2]))
        elif c[1]=='spell' and c[4] in DIS and c[2] in mx:
            q={k:hp[k]/mx[k] for k in mx if hp.get(k) and mx[k]}
            if q:
                w=min(q,key=q.get); C.append((t,c[4],c[3],w,q[w]))
    return r[-18:],[(round(t,1),s,v,w,round(x,2),[k for d,k in dead if 0<=d-t<=4]) for t,s,v,w,x in C]
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(g+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with Pool(5) as p: Z=p.map(one,rs)
    A=[(z[0],)+c for z in Z for c in z[1]]
    print(len(Z),'场 驱散',len(A),'最低血<65%',sum(a[5]<.65 for a in A),'<50%',sum(a[5]<.5 for a in A),'4秒内死人',sum(bool(a[6]) for a in A))
    for a in A:
        if a[6]: print(a)
