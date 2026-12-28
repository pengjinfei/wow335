"""deathtrend.py：历轮全量每场的结局和队员死亡次数（按 terminal.json + death 事件）。"""
import gzip,glob,os,re,json,collections
from multiprocessing import Pool
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(r):
    m=re.search(r'/[lhw]full(\d+)([\da-z])/',r+'/')
    try: tr=json.load(open(r+'/terminal.json')); f=tr['terminal_row'].split('\t')
    except Exception: return
    n=0
    if os.path.exists(r+'/events.tsv.gz'):
        for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
            c=l.split('\t',3)
            if len(c)>3 and c[1]=='death' and 'death_snapshot' in l: n+=1
    return int(m[1]),f[3],n,tr['scenario'].split('-')[1],r[len(D):]
if __name__=='__main__':
    rs=glob.glob(D+'[lhw]full*/realm*')
    with Pool(8) as p: X=[x for x in p.imap_unordered(one,rs,8) if x]
    g=collections.defaultdict(list)
    for x in X: g[x[0]].append(x)
    for k in sorted(g):
        v=g[k]; print(k,'场',len(v),'通关',sum(x[1]=='kill' for x in v),'零死亡通关',sum(x[1]=='kill' and x[2]==0 for x in v),'团灭',sum(x[1]=='wipe' for x in v),'中止',sum(x[1]=='aborted' for x in v),'死人的场',' '.join(f'{x[3]}:{x[2]}' for x in v if x[2] or x[1]!='kill'))
