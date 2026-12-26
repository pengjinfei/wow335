# 首领/精英被输出抢仇恨：每场次数、谁、之后 6 秒打在他身上的伤害占满血比例、是否死亡
import glob,gzip,re,sys,collections
from multiprocessing import Pool
def one(r):
    dun=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]; T=collections.Counter(); H=collections.Counter(); cls={}; U=collections.defaultdict(list); D=collections.defaultdict(list); mx={}; dead=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            k={'48666':'贼','49238':'萨','60043':'萨','42833':'法','42859':'法','53007':'牧','48066':'牧'}.get(c[4])
            if k: cls[c[2]]=k
        elif c[1]=='death' and len(c[2])==4: dead.append((t,c[2]))
        elif c[1]=='damage' and len(c[3])==4 and c[6].isdigit(): D[(c[2],c[3])].append((t,int(c[6])))
        elif c[7].startswith('unit:') and 'combat=true' in c[7]:
            m=re.search(r't1=(\d+):(\d+)(?: t2=(\d+):(\d+))?',c[7]); h=re.search(r'hp=(\d+)/(\d+)',c[7])
            if m: U[c[2]].append((t,c[3],m[1],int(m[2]),m[3],int(m[4] or 0),c[5],int(h[2]),int(h[1])))
        elif c[7].startswith('resource:'):
            m=re.search(r'hp=\d+/(\d+)',c[7]); mx[c[2]]=int(m[1]) if m else 1
    if not T: return None
    tk=T.most_common(1)[0][0]; out=[]
    for g,q in U.items():
        prev=None
        for t,v,a,x,b,y,e,hm,hp in q:
            if v!=prev and prev==tk and len(v)==4 and v!=tk and a==v and b==tk and y>3000 and hm>40000:
                dm=sum(d for s,d in D[(g,v)] if t-1<=s<=t+6)
                out.append((dun,e,hm,cls.get(v,'?'),round(t-q[0][0]),round(x/y,2),round(dm/mx.get(v,1),2),any(p==v and t<=s<=t+8 for s,p in dead),r,round(t)))
            prev=v
    return out
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(g+'/realm*'))]
    with Pool(6) as p: Z=[o for q in p.map(one,rs) if q for o in q]
    print(len(rs),'场 被抢次数',len(Z),'致死',sum(o[7] for o in Z)); C=collections.Counter
    print('职业',C(o[3] for o in Z)); print('开打后秒数',sorted(C(min(o[4]//5*5,40) for o in Z).items())); print('首领',sum(o[2]>200000 for o in Z))
    print('之后 6 秒掉血≥50%满血',sum(o[6]>=.5 for o in Z)); [print(o) for o in sorted(Z,key=lambda o:-o[6])[:14]]
    print(C(o[0] for o in Z))
