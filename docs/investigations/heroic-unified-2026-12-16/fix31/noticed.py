# 有集合点的非首领组：第一次进战斗时，是坦克出手拉的，还是坦克还没出手就被发现（按副本/组汇总，场均）
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
R='/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/'
def packs(mp):
    o={}
    for f in glob.glob(R+f'{mp}-*.route'):
        for l in open(f):
            m=re.match(r'pack (\d+) ([-\d.]+) ([-\d.]+)',l)
            if m and ' hold=' in l and (s:=re.search(r'spawns=([\d,]+)',l)):
                for x in s[1].split(','): o[x]=(int(m[1]),'from' if ' from=' in l else '','stay' if ' stay=1' in l else '')
    return o
def job(r):
    try: tank=next(re.search(r'Low: (\d+)',open(f).read())[1] for f in glob.glob(r+'/rosters/*slot-*.tsv') if 'paladin_prot' in open(f).read())
    except StopIteration: return
    P=None;seen={};last=collections.deque(maxlen=40)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if P is None and 'tank_state' in c[7]: P=packs(c[6]); mp=c[6]
        if c[1] in('spell','damage') and c[2]==tank and c[3] not in('0',''): last.append(t)
        if P and 'creature_engage' in c[7]:
            m=re.search(r'spawn_id=(\d+)',c[7]); k=P.get(m[1]) if m else None
            if k and k not in seen:
                d=re.search(r'victim_dist=([\d.]+)',c[7]); 
                how='拉' if any(0<=t-x<2.5 for x in last) else ('发现坦克' if c[3]==tank else '发现队友')
                seen[k]=(how,float(d[1]) if d else 0)
    return mp if P else None,r,seen
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    T=collections.defaultdict(lambda:collections.defaultdict(list))
    with ProcessPoolExecutor(5) as e:
        for x in e.map(job,rs):
            if x and x[0]:
                for k,(h,d) in x[2].items(): T[(x[0],)+k][h].append(d)
    for k,v in sorted(T.items()):
        n=sum(map(len,v.values())); b=len(v['发现坦克'])
        if b and b>=n/2: print(*k,f'{b}/{n} 坦克先被发现 距离',sorted(round(d) for d in v['发现坦克']),'拉',len(v['拉']),'队友',len(v['发现队友']))
    print('组数',len(T))
