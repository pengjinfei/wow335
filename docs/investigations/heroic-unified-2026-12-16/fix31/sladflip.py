# 斯拉德兰期间每名输出：AI 拍数、dps assist 与 focus boss 成功次数（来回换目标）、attack snake wrap 成功次数
import gzip,glob,re,sys,collections
from multiprocessing import Pool
def one(f):
    C=collections.defaultdict(collections.Counter); on=False; last=0
    for i,l in enumerate(gzip.open(f,'rt',errors='replace')):
        m=re.match(r"(\w+)five A:(.*?) - (\w+)",l)
        if "A:slad'ran focus boss - OK" in l: 
            on=True; last=i
        if on and i-last>60000: break
        if on and m and m[3]=='OK' and m[2] in("slad'ran focus boss","dps assist","attack snake wrap","drop target"): C[m[1][-2:]][m[2]]+=1
        t=re.match(r'(\w+)five --- AI Tick',l)
        if on and t: C[t[1][-2:]]['tick']+=1
    return '/'.join(f.split('/')[-3:-1]),{k:dict(v) for k,v in C.items() if "slad'ran focus boss" in v}
if __name__=='__main__':
    fs=[f"{r}/Playerbots.txt.gz" for r in sys.argv[1:]]
    with Pool(6) as p:
        for r,c in sorted(p.imap_unordered(one,fs)): print(r,c)
