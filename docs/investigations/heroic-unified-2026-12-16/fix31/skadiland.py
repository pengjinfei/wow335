# 每场之巅：斯卡迪落地(二阶段)时首个目标、之前 3 秒战斗人数、是否随即重置
import glob,gzip,re,sys
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try:
        if 'heroic-up' not in open(r+'request.json').read(): return
    except OSError: return
    ic=[];o=[];d=None
    try:
        for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
            if 'team_stage' in l: ic.append((int(l.split('\t')[0]),l.rstrip()[-1]))
            elif 'creature_e' in l and l.split('\t')[5]=='26693':
                c=l.split('\t');t=int(c[0]);v=re.search(r'victim=(.*?) victim_entry=(\d+)',c[7])
                o.append((t//1000,'接战 '+('队员' if v[2]=='0' else v[1]) if v else '脱战','战斗人数',[x for s,x in ic if t-4000<s<=t]))
            elif '\tdeath\t' in l and l.split('\t')[5]=='26693': d=1
    except EOFError: pass
    return '/'.join(r.rstrip('/').split('/')[-2:]),o
if __name__=='__main__':
    rs=[r for r in glob.glob(sys.argv[1]+'/*/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(5) as p: R=[x for x in p.map(j,rs,chunksize=8) if x]
    print(len(R),'场');[print(x[0],*x[1]) for x in R if x[1]]
