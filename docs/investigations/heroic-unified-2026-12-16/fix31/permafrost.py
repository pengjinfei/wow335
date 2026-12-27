# 加弗斯特战：每人每段永冻的最高层数，>=15 层的段里首领离该队员多远、最近岩石多远。用法（在批次目录下跑）：python3 permafrost.py [-v] '<批次通配>'...
import gzip,glob,re,sys,math,collections
from multiprocessing import Pool
def one(r):
    P={};B={};S=collections.defaultdict(dict);rocks=[];role={};dm=collections.Counter();dead=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])//1000;d=c[7]
        if d.startswith('pos:'): P[(c[2],t)]=tuple(map(float,d[4:].split(',')[:2]))
        elif c[5]=='36494' and d.startswith('unit:pos') and 'combat=true' in d: B[t]=tuple(map(float,d[9:].split(',')[:2]))
        elif c[4]=='70336' and d.startswith('aura:') and len(c[2])==4: S[c[2]][t]=0 if 'off' in d[:8] else int(c[6])
        elif c[1]=='damage' and c[4]=='70336': dm[c[3]]+=int(c[6])
        elif c[4]=='68788' and 'dst=' in d: rocks.append((t+3,)+tuple(map(float,re.search(r'dst=([-\d.]+),([-\d.]+)',d).groups())))
        elif c[1]=='spell' and len(c[2])==4: role.setdefault(c[2],{'48066':'牧','48665':'贼','48666':'贼','49238':'萨','49271':'萨','42833':'法','42891':'法','48827':'坦','53595':'坦'}.get(c[4])) if c[4] in ('48066','48665','48666','49238','49271','42833','42891','48827','53595') else None
        elif c[1]=='death' and len(c[2])==4: dead.append((c[2],t))
    if not B: return r,[],0,0,[]
    a,b=min(B),max(B); out=[]
    for w,s in S.items():
        seg=[]
        for t in sorted(s)+[10**9]:
            v=s.get(t,0)
            if seg and (v==0 or v<seg[-1][1]):
                pk=seg[-1][1]
                if pk>=15:
                    x=[(q,n) for q,n in seg if n>=10]; q=x[0][0]
                    bd=[math.dist(P[(w,u)],B[u]) for u,_ in x if (w,u) in P and u in B]
                    rd=min([math.dist(P[(w,q)],(X,Y)) for T,X,Y in rocks if T<=q] or [999]) if (w,q) in P else -1
                    out.append((role.get(w),q,seg[-1][0],pk,round(sum(bd)/len(bd)) if bd else -1,round(rd)))
                seg=[]
            if v: seg.append((t,v))
    return r,out,b-a,sum(dm.values())/1000,[role.get(w) for w,t in dead if a<=t<=b+5]
if __name__=='__main__':
    v='-v' in sys.argv
    for g in [x for x in sys.argv[1:] if x!='-v']:
        rs=sorted(r for p in g.split(',') for r in glob.glob(p+'/realm*') if glob.glob(r+'/events.tsv.gz') and 'heroic-pos' in open(r+'/request.json').read())
        with Pool(6) as p: Z=[z for z in p.map(one,rs) if z[2]]
        n=len(Z); E=[x for z in Z for x in z[1]]
        print(g,n,'场 15层以上每场 %.2f 段'%(len(E)/n),dict(collections.Counter(x[0] for x in E)),'永冻伤害k %.0f 战斗秒 %.0f'%(sum(z[3] for z in Z)/n,sum(z[2] for z in Z)/n),'死',[z[4] for z in Z if z[4]])
        if v:
            for z in Z:
                for x in z[1]: print('  ',z[0],'%s %d-%d 秒 峰值%d 首领均距%d 起时最近岩石%d'%x)
