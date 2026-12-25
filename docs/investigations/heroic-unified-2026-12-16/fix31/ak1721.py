# 安卡赫特 1721 组（4 只施法者）：谁开的、打多久、每只停在哪（离集合点/离最近的治疗）、坦克最低血、1745 组何时醒
# 用法：ak1721.py <批次>...
import glob,gzip,re,sys,math
from concurrent.futures import ProcessPoolExecutor
A={'131942','131993','131994','132056'}; HOLD=(461.9,-852.4)
def job(r):
    if 'heroic-ak' not in open(r+'/request.json').read(): return
    ids={}
    for f in glob.glob(r+'/rosters/*slot-*.tsv'):
        s=open(f).read(); ids['坦' if 'paladin_prot' in s else '治' if 'priest' in s else s[-9:]]=re.search(r'Low: (\d+)',s)[1]
    G={};B=None;P={};heal=[];hp=[];last=0;first=None;how='被发现'
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;d=c[7]
        if c[2]==ids['坦']:
            if c[1] in('spell','damage') and c[3] not in('0',''): last=t
            if (m:=re.match(r'resource:hp=(\d+)/(\d+)',d)): hp.append((t,int(m[1])/int(m[2])))
        if c[2]==ids['治'] and (m:=re.match(r'pos:([-\d.]+),([-\d.]+)',d)): heal.append((t,float(m[1]),float(m[2])))
        if d.startswith('creature_engage') and (m:=re.search(r'spawn_id=(\d+)',d)):
            if m[1] in A:
                if first is None: first=t; how='拉的' if t-last<2.5 else '被发现'
                G[c[2]]=[t,None]
            elif first and not B and m[1] in W and t>=first: B=t
        if c[2] in G and (m:=re.match(r'unit:pos=([-\d.]+),([-\d.]+),.*?alive=(\w+)',d)):
            if m[3]=='false': G[c[2]][1]=G[c[2]][1] or t
            elif not G[c[2]][1]: P.setdefault(c[2],[]).append((t,float(m[1]),float(m[2])))
    if not first: return r[-20:],'没开'
    end=max(g[1] or g[0] for g in G.values()); o=[]
    for g,q in P.items():
        x=q[-1]; h=min(heal,key=lambda a:abs(a[0]-x[0])); o.append((round(math.dist(x[1:],HOLD)),round(math.dist(x[1:],h[1:]))))
    log=0
    for f in glob.glob(r+'/Playerbots*gz'):
        log=sum('refused: anchor' in l and 'Twilight' in l for l in gzip.open(f,'rt',errors='replace'))
    return r.split('/')[-2]+'/'+r[-6:],how,f'{first:.0f}-{end:.0f} 共{end-first:.0f}秒','坦最低%.0f%%'%(100*min(h for t,h in hp if first<=t<=end)),'停在(离坡道口,离治疗)',o,'1745醒',B and round(B-first),'暮光追击被拒',log
R='/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/619-ahnkahet.route'
W={x for l in open(R) if l.startswith('pack 1745 ') for x in re.search(r'spawns=([\d,]+)',l)[1].split(',')}
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with ProcessPoolExecutor(5) as e:
        for x in sorted(filter(None,e.map(job,rs)),key=str): print(*x)
