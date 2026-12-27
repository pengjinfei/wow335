import sys,glob,collections,statistics as st
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from multiprocessing import Pool
import icewalk
if __name__=='__main__':
    for g in sys.argv[1:]:
        rs=[r for p in g.split(',') for r in glob.glob(p+'/realm*') if glob.glob(r+'/events.tsv.gz') and 'heroic-pos' in open(r+'/request.json').read()]
        with Pool(8) as p: Z=p.map(icewalk.wrap,rs)
        E=[x for r,o in Z for x in o if not icewalk.walked(x)]; n=len(Z)
        print(g[:40],n,'场 次/场 %.1f 跳/次 %.2f 伤/次 %.0f'%(len(E)/n,sum(x[2] for x in E)/len(E),sum(x[3] for x in E)/len(E)),'跳数分布',sorted(collections.Counter(min(x[2],9) for x in E).items()))
        for k in '贼法萨牧坦':
            e=[x for x in E if x[0]==k]
            if e: print('  ',k,'次/场 %.2f 跳/次 %.2f 伤/场 %.0f'%(len(e)/n,sum(x[2] for x in e)/len(e),sum(x[3] for x in e)/n))
        print('   每场',sorted(round(sum(x[3] for x in o if not icewalk.walked(x))/1000) for r,o in Z))
