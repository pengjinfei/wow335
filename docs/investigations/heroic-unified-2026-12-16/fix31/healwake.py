# 新一段挨打（该队员前 5 秒没挨打）开始后 6 秒内掉到 70% 以下：牧师第一次对其施法要多久，按牧师当时是否在战斗分组
import gzip,glob,re,sys,collections,statistics as st
from multiprocessing import Pool
H={'48066','48068','48071','48063','53007','52985','48113','33206','53000','47750','52983','52984'}
def one(r):
    C={};hp={};dm=collections.defaultdict(list);heal=collections.defaultdict(list);pr=collections.Counter();dead={};cast=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        ms=int(c[0]);d=c[7]
        if d.startswith('resource:'):
            m=re.search(r'hp=(\d+)/(\d+).*in_combat=(\w+).*casting=(\d+)',d); hp[(c[2],ms//1000)]=(int(m[1]),int(m[2])); C[(c[2],ms//1000)]=(m[3]=='true',m[4])
        elif c[1]=='damage' and len(c[3])==4 and len(c[2])!=4 and c[6].isdigit(): dm[c[3]].append((ms,int(c[6])))
        elif c[1]=='spell' and len(c[2])==4:
            if c[4] in ('48066','48068','48113'): pr[c[2]]+=1
            cast.append((ms,c[2],c[3],c[4]))
        elif c[1]=='death' and len(c[2])==4: dead.setdefault(c[2],[]).append(ms)
    if not pr: return r,[]
    P=pr.most_common(1)[0][0]; pc=[x for x in cast if x[1]==P]; out=[]
    for w,L in dm.items():
        if w==P: continue
        last=-10**9
        for i,(t,x) in enumerate(L):
            fresh=t-last>5000; last=t
            if not fresh: continue
            s=t//1000; h=hp.get((w,s-1)) or hp.get((w,s)); 
            if not h: continue
            loss=sum(v for u,v in L if t<=u<=t+4000)
            if loss<0.3*h[1]: continue
            k=C.get((P,s)) or C.get((P,s-1))
            if not k: continue
            f=next((u-t for u,_,tg,_ in pc if u>=t and (tg==w)),99999); a=next((u-t for u,_,_,_ in pc if u>=t),99999)
            dd=any(t<=u<=t+8000 for u in dead.get(w,[]))
            out.append((k[0],k[1]!='0',f,a,loss/h[1],dd,w,t//1000))
    return r,out
if __name__=='__main__':
    v='-v' in sys.argv
    for g in [a for a in sys.argv[1:] if a!='-v']:
        rs=sorted(r for p in g.split(',') for r in glob.glob(p+'/realm*') if glob.glob(r+'/events.tsv.gz'))
        with Pool(6) as p: Z=p.map(one,rs)
        print(g,len(Z),'场')
        for ic in (True,False):
            e=[x for _,o in Z for x in o if x[0]==ic]
            if not e: continue
            q=lambda i,p:sorted(x[i] for x in e)[int(len(e)*p)]/1000
            print('  牧师','在战斗' if ic else '不在战斗','次',len(e),'首个治疗到该队员 中位 %.1f 九成 %.1f 秒'%(q(2,.5),q(2,.9)),'任意出手中位 %.1f'%q(3,.5),'超过2.5秒占 %.0f%%'%(100*sum(x[2]>2500 for x in e)/len(e)),'死亡',sum(x[5] for x in e))
        if v:
            for r,o in Z:
                for x in o:
                    if not x[0] and (x[5] or x[2]>2500): print('    ',r,x[7],x[6],'首治疗 %.1f 出手 %.1f 掉血 %.0f%%'%(x[2]/1000,x[3]/1000,100*x[4]),'读条' if x[1] else '','死' if x[5] else '')
