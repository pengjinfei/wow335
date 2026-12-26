import sys,glob,gzip,re,collections
from multiprocessing import Pool
sys.path.insert(0,'/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/docs/investigations/heroic-unified-2026-12-16/fix31')
from kicks import S,IM
C=collections.Counter
def one(r):
    dun=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]; o=C(场=1); T=C(); D=[]; last=0
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        last=int(c[0])
        if c[1]=='spell' and c[4] in('48827','48952','53595'): T[c[2]]+=1
        elif c[1]=='damage' and c[5]!='0' and len(c[3])==4 and c[6].isdigit(): D.append((c[3],c[4],c[5],int(c[6])))
    tk=T.most_common(1)[0][0] if T else ''
    for v,s,e,d in D:
        x=S.get(s); k=x[1] if x and x[0] and e not in IM else '其他'
        o[('坦' if v==tk else '非坦')+k]+=d/1000
    o['分']=last/60000; return dun,o
if __name__=='__main__':
    A={}
    for nm,gs in(('新',sys.argv[1].split(',')),('旧','lfull98[1-4],hfull98[5-9],lfull103[1-4],hfull103[5-9]'.split(','))):
        with Pool(4) as p: Z=p.map(one,[r for g in gs for r in sorted(glob.glob(g+'/realm*'))])
        A[nm]={d:sum((o for x,o in Z if x==d),C()) for d in {d for d,_ in Z}}
    W={d:o['场'] for d,o in A['新'].items()}; n=sum(W.values())
    for nm in A:
        K=['分']+[a+b for a in('坦','非坦') for b in('控制治疗','大伤害','普通','其他')]
        print(nm,' '.join(f"{k} {sum(A[nm][d][k]/A[nm][d]['场']*W[d] for d in W)/n:.1f}" for k in K))
    print('用时',' '.join(f"{d} {A['旧'][d]['分']/A['旧'][d]['场']:.1f}→{A['新'][d]['分']/A['新'][d]['场']:.1f}" for d in sorted(W)))
