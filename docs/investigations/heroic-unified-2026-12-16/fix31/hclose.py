import sys;sys.path.insert(0,sys.argv[1])
import hhit,collections,re
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    C=collections.Counter();n=0
    with ProcessPoolExecutor(6) as e:
        for r in e.map(hhit.job,sys.argv[2:]):
            n+=1
            for x in r:
                w=x[5][-1]+x[5][-2];m=[(float(a),int(b)) for a,b in re.findall(r'\(([\d.]+), (\d+)\)',x[5][-1])]
                near=min((a for a,b in m),default=99);fr=any(b<=90 and a<=10 for a,b in m)
                C[x[2],'<=2.2' if near<=2.2 else '>2.2','infront' if fr else 'behind']+=1
    print(n,{k:round(v/n,2) for k,v in sorted(C.items())})
