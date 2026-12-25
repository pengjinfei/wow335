# 每次开拉（dungeon-run … pull item=）后 400 行内：各非坦队员 move to position 是否成功；失败者随后是否在战斗引擎里站着
import gzip,glob,re,sys,collections
from multiprocessing import Pool
def one(f):
    L=gzip.open(f,'rt',errors='replace'); cur=None; n=0; C=collections.Counter()
    def close():
        if not cur: return
        for b,v in cur.items(): C[v]+=1
    for l in L:
        if ' pull item=' in l and l.startswith('dungeon-run bot='): close(); cur={}; n=0; continue
        if cur is None: continue
        n+=1
        m=re.match(r'(\w+five) A:move to position - (\w+)',l)
        if m:
            if m[2]=='OK': cur[m[1]]='退回' if cur.get(m[1]) in (None,'退回') else '先拒后退'
            elif m[2]=='FAILED' and m[1] not in cur: cur[m[1]]='只被拒'
        elif 'pull end bot=' in l: close(); cur=None
    return f.split('/')[-3]+'/'+f.split('/')[-2],C
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/Playerbots.txt.gz')]
    T=collections.Counter()
    with Pool(4) as p:
        for r,c in p.imap_unordered(one,fs): T+=c
    print(len(fs),T)
