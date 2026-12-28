"""stairs.py <批次...>：岩石大厅法庭战，法师/萨满/牧师站在台阶上（离集合处 25 码以上）的秒数和其中挨近战的伤害，按人。"""
import gzip,sys,glob,os,json,math,re
from multiprocessing import Pool
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(f):
    r=os.path.dirname(f)
    try:
        if 'hos' not in json.load(open(r+'/terminal.json'))['scenario']: return
    except Exception: return
    ev=[l.rstrip('\n').split('\t') for l in gzip.open(f,'rt',errors='replace')]
    sp=[int(e[0]) for e in ev if e[7].startswith('tribunal_add_spawn')]
    if not sp: return
    a,b=sp[0]-3000,sp[-1]+40000
    ro={}
    for e in ev:
        m=re.search(r'\bA:(penance|flash heal|frostbolt|fireball|scorch|lightning bolt|lava burst)\b',e[7])
        if e[7].startswith('heal_actions'): ro[e[2]]='牧'
        if e[1]=='spell' and e[4] in ('42833','42859','42891','55360','42926'): ro[e[2]]='法'
        if e[1]=='spell' and e[4] in ('49238','60043','49271'): ro[e[2]]='萨'
    up={};last={};hit={};dead=[]
    for e in ev:
        t=int(e[0])
        if not a<=t<=b: continue
        if e[2] in ro and e[7].startswith('pos:'):
            x,y=map(float,e[7][4:].split(',')[:2]); d=math.hypot(x-915,y-355); last[e[2]]=d
            if d>20 and x+y>1285: up[ro[e[2]]]=up.get(ro[e[2]],0)+1
        if e[1]=='damage' and e[3] in ro and last.get(e[3],0)>20:
            n=e[6] if len(e)>6 and e[6].isdigit() else '0'
            hit[ro[e[3]]]=hit.get(ro[e[3]],0)+int(n)
        if e[1]=='death' and e[2] in ro: dead.append((t//1000,ro[e[2]],round(last.get(e[2],0))))
    return r[len(D):],up,hit,dead
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(D+b+'/realm*/events.tsv.gz')]
    with Pool(6) as p: R=sorted(filter(None,p.imap_unordered(one,fs)))
    print('场次',len(R)); s={}
    for r,u,h,d in R:
        for k,v in u.items(): s.setdefault(k,[]).append(v)
        if d or max(u.values(),default=0)>=15: print(r,u,h,d)
    for k,v in s.items(): print(k,'每场台阶上秒数 均',round(sum(v)/len(R),1),'最多',max(v))
