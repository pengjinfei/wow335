import sys,glob,collections,re
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from missed import *
from kicks import IM
if __name__=='__main__':
    print('免疫',[e for e in('34928','35451','35119','36842','35569') if e in IM])
    W={}
    for nm,gs in(('新',sys.argv[1].split(',')),('旧','lfull98[1-4],hfull98[5-9],lfull103[1-4],hfull103[5-9]'.split(','))):
        rs=[r for g in gs for r in sorted(glob.glob(g+'/realm*'))]
        with Pool(4) as p: E=[e for q in p.map(one,rs) for e in q if e[1] not in IM]
        N=collections.Counter(re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1] for r in rs)
        if nm=='新': W=N
        f=lambda c:sum(sum(1 for e in E if e[0]==d and c(e))/N[d]*W[d] for d in W if N[d])/sum(W.values())
        print(nm,'每场读完：控制治疗 %.2f 大伤害 %.2f | 有打断闲着且够得着 %.2f'%(f(lambda e:e[3]!='大伤害'),f(lambda e:e[3]=='大伤害'),f(lambda e:any(s[1]=='闲' for s in e[6]))))
