"""hosdown.py <批次...>：法庭战。首波前 10 秒离集合点 22 码以上的远程人数；首波后战斗中远程“跟随”执行次数；法庭段死亡。"""
import gzip,sys,glob,os,json,math,re
from multiprocessing import Pool
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(r):
    if 'hos' not in json.load(open(r+'/terminal.json'))['scenario']: return
    ev=[l.rstrip('\n').split('\t') for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace')]
    sp=[int(e[0]) for e in ev if e[7].startswith('tribunal_add_spawn')]
    if not sp: return
    a,b=sp[0],sp[-1]+30000; ro={}
    for e in ev:
        if e[1]=='spell' and e[4] in ('42833','42859','42891','55360','42926'): ro[e[2]]='法'
        if e[1]=='spell' and e[4] in ('49238','60043','49271'): ro[e[2]]='萨'
        if e[7].startswith('heal_actions'): ro[e[2]]='牧'
    late=set(); dead=[]; fight={}
    for e in ev:
        t=int(e[0])
        if a-10000<=t<a and e[2] in ro and e[7].startswith('pos:'):
            x,y=map(float,e[7][4:].split(',')[:2])
            if math.hypot(x-915,y-355)>22: late.add(ro[e[2]])
        if a<=t<=b and e[1]=='death' and 'death_snapshot' in e[7]: dead.append((t//1000,ro.get(e[2],e[2])))
    # Playerbots 日志没有时间戳：用同段里带 app_ms 的行定时
    now=0; n={}; blocked=0; suf={'b':'牧','d':'法','e':'萨'}
    for l in gzip.open(r+'/Playerbots.txt.gz','rt',errors='replace'):
        m=re.search(r'app_ms=(\d+)',l)
        if m: now=int(m[1])
        if not a<=now<=b: continue
        m=re.match(r'\S*(\w)nfive (.*)',l)
        if not m or m[1] not in suf: continue
        if m[2].startswith('A:follow - OK'): n[suf[m[1]]]=n.get(suf[m[1]],0)+1
        if 'tribunal of ages made action follow useless' in m[2]: blocked+=1
    return r[len(D):],late,n,blocked,dead
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(D+g+'/realm*') if os.path.exists(r+'/Playerbots.txt.gz')]
    with Pool(8) as p:
        for x in sorted(filter(None,p.imap_unordered(one,rs))): print(x[0],'首波前未下台阶',x[1] or 0,'| 战斗中跟随',x[2] or 0,'拦下',x[3],'| 死亡',x[4])
