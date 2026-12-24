# 第 81 轮判据：verify81.py <批次目录…>
# 法庭：坦克带 >=2 只护卫者时离集合点 >25 码（追上台阶）和挪动的秒数、盗贼每场吃顺劈、召唤者对非坦伤害；全部：rest at hold 触发和到达
import sys,gzip,re,glob,collections,math
from concurrent.futures import ProcessPoolExecutor
HOLD=(915.0,355.0)
def job(d):
    sc=re.search(r'heroic-(\w+?)5?-run',open(d+'/request.json').read())[1];g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    rest=[l.strip() for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace') if ' rest at hold ' in l]
    h=None
    if sc=='hos':
        tk=next(k for k,v in g.items() if v=='paladin');on={};was=last=None;sec=far=mv=0;rg=0;rh=0;bolt=0;tb=0
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000;s=c[7]
            if c[2]==tk and s.startswith('pos:'):
                p=tuple(map(float,s[4:].split(',')))
                last,was=was,p[:2]
                if sum(1 for tt,v,q in on.values() if t-tt<1.6 and v==tk and math.dist(q,p[:2])<8)>=2: sec+=1;far+=math.dist(p[:2],HOLD)>25;mv+=last is not None and math.dist(p[:2],last)>2
            elif s.startswith('unit:pos') and c[5]=='27983' and 'alive=true' in s: on[c[2]]=(t,c[3],tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+)',s).groups())))
            elif c[1]=='damage' and c[3] in g:
                if c[4]=='42724' and g[c[3]]=='rogue' and int(c[6]): rg+=int(c[6]);rh+=1
                elif c[5]=='27984':
                    if c[3]==tk: tb+=int(c[6])
                    else: bolt+=int(c[6])
        h=(sec,far,mv,rh,rg,bolt,tb)
    return '/'.join(d.split('/')[-2:]),sc,rest,h
if __name__=='__main__':
    ds=sorted(r.rstrip('/') for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz'))
    with ProcessPoolExecutor(8) as p: R=list(p.map(job,ds))
    for n,sc,rest,h in R:
        if rest: print(n,sc,'rest at hold',len(rest),[re.search(r'item=.*',x)[0] for x in rest])
    H=[h for *_,h in R if h]
    if H: print('法庭',len(H),'场，每场均值：带两只以上秒数 %.0f，其中离集合点>25码 %.1f、在挪动 %.1f；盗贼吃顺劈 %.2f 次 %.0f；召唤者伤非坦 %.0f、伤坦克 %.0f'%tuple(sum(x[i] for x in H)/len(H) for i in range(7)),'最大非坦',max(x[5] for x in H),'追上台阶>=5秒的场',sum(x[1]>=5 for x in H))
