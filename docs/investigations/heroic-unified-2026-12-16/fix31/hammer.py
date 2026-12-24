# 坦克动作采样里「正义之锤 USELESS 且这一拍什么都没做」时，脚边(<=6码)有没有打着坦克的怪；其中非坦第二仇恨 >=60% 的占比；之后 6 秒内转非坦
import gzip,glob,re,collections,math,sys
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def f(d):
    q=re.search(r'heroic-(\w+)',open(d+'/request.json').read())[1]
    pos=None;tk=None;U={};C=collections.Counter();cur=None;watch=[];lastH=0
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        p=l.rstrip('\n').split('\t')
        if len(p)<8 or not p[0].isdigit(): continue
        t=int(p[0]);s=p[7]
        if s.startswith('pos:') and p[2].isdigit() and int(p[2])>=1000:
            tk=min(tk or p[2],p[2],key=int)
            if p[2]==tk: pos=tuple(map(float,s[4:].split(',')))
        elif s.startswith('unit:pos') and pos:
            if 'alive=true combat=true' in s:
                m=re.match(r'unit:pos=([-\d.]+),([-\d.]+),([-\d.]+)',s);x=tuple(map(float,m.groups()))
                th=re.search(r't1=(\d+):(\d+) t2=(\d+):(\d+)',s)
                r=int(th[4])/max(1,int(th[2])) if th and th[1]==tk and int(th[3])>=1000 else 0
                U[p[2]]=(t,p[3],math.dist(x,pos),r)
                for w in watch:
                    if p[2] in w[1] and p[3]!=tk and p[3].isdigit() and int(p[3])>1000: C['转走']+=1;w[1].discard(p[2])
            else: U.pop(p[2],None)
        elif p[1]=='spell' and p[2]==tk and p[4]=='53595': lastH=t
        elif s.startswith('tank_actions:0:'):
            cur=(t,s)
        elif s.startswith('tank_actions') and cur and t==cur[0]: cur=(t,cur[1]+s.split(':',2)[2])
        if cur and t>cur[0]:
            a=cur[1];cur=None;C['拍']+=1
            watch=[w for w in watch if t-w[0]<6000]
            if 'hammer of the righteous - USELESS' in a and 'no actions executed' in a and t-lastH>6000:
                near={k for k,v in U.items() if t-v[0]<1500 and v[1]==tk and v[2]<=6}
                if near:
                    C['空拍有脚边怪']+=1;thin={k for k in near if U[k][3]>=.6}
                    if thin: C['其中领先薄']+=1;watch.append((t,thin))
    return q,C
if __name__=='__main__':
    ds=[x[:-14] for g in sys.argv[1:] for x in glob.glob(D+g+'/realm*/events.tsv.gz')]
    T=collections.defaultdict(collections.Counter)
    with ProcessPoolExecutor(3) as ex:
        for q,c in ex.map(f,ds): T[q]+=c;T[q]['场']+=1
    for q,c in sorted(T.items()): n=c['场'];print(q,n,'每场 空拍有脚边怪 %.1f  领先薄 %.1f  随后转走 %.1f  总拍 %.0f'%(c['空拍有脚边怪']/n,c['其中领先薄']/n,c['转走']/n,c['拍']/n))
