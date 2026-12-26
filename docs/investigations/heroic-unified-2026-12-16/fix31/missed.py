# 关键读条被读完时，队里每个打断技能的状态：闲着(距离够/不够) / 冷却中(上次用在: 不可断、普通、关键)。关键=控制(恐惧/变羊/昏迷/魅惑/占据/沉默)、治疗、每次伤害>=阈值
import glob,gzip,re,sys,collections,pickle,math,bisect
from multiprocessing import Pool
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from sdbc import load
S=load(); CTRL={2,5,6,7,12,25,27,60}; HEAL={10,67,136}
K={'1766':('脚踢',10,7),'57994':('风剪',6,27),'2139':('反制',24,32)}
AV={(e,s):float(v) for e,s,v in (l.split('\t') for l in open(sys.path[0]+'/cast_avg_damage.tsv').read().split('\n')[1:] if l)}
def ok(s): x=S.get(int(s)); return bool(x and x['prev']==1 and (x['int'] or x['chint']))
def big(e,s):
    x=S[int(s)]
    if any(a in CTRL for a in x['aura']): return '控制'
    if any(a in HEAL for a in x['eff']) or 8 in x['aura']: return '治疗'
    return '大伤害' if AV.get((e,s),0)>=4000 else None
def one(r):
    dun=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]
    pos={};use=collections.defaultdict(list);have={};ent={};ev=[];cur=collections.defaultdict(lambda:(0,None)); X=[]
    L=[l.rstrip('\n').split('\t') for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace')]
    L=[c for c in L if len(c)>7 and c[0].isdigit()]
    for c in L:
        if c[1]=='spell' and c[4] in K and len(c[2])==4: have.setdefault((c[2],c[4]),1)
        if 'cast_cancel' in c[7]: X.append((int(c[0])/1000,c[2],c[4]))
    xs=collections.defaultdict(list)
    for t,g,s in X: xs[g].append((t,s))
    for c in L:
        t=int(c[0])/1000;d=c[7]
        if d.startswith('pos:'):
            p=d[4:].split(','); 
            try: pos[c[2]]=(t,)+tuple(map(float,p[:3]))
            except ValueError: pass
        elif d.startswith('unit:'):
            m=re.match(r'unit:pos=([-\d.]+),([-\d.]+),([-\d.]+)',d); ent[c[2]]=c[5]
            if m: pos[c[2]]=(t,)+tuple(map(float,m.groups()))
            m=re.search(r'casting=(\d+)',d)
            if m and m[1]!='0': cur[c[2]]=(t,m[1])
        elif c[1]=='spell':
            if c[4] in K and len(c[2])==4:
                s=next((s for a,s in xs[c[3]] if abs(a-t)<.2),None)
                if s: u='关键' if ok(s) and big(ent.get(c[3],'0'),s) else '普通'
                else: u='按空'
                use[(c[2],c[4])].append((t,u))
            elif c[5]!='0' and len(c[2])!=4:
                m=re.search(r'cast_ms=(\d+)',d)
                if ok(c[4]) and m and int(m[1])>=1000 and big(c[5],c[4]):
                    st=[]
                    for (b,k) in have:
                        if b not in pos or c[2] not in pos: continue
                        q=[u for u in use[(b,k)] if t-int(m[1])/1000-u[0]<K[k][1] - 0 and u[0]<=t]
                        dist=math.dist(pos[b][1:],pos[c[2]][1:])
                        st.append((K[k][0],('冷却:'+q[-1][1]) if q else ('闲' if dist<=K[k][2] else '闲远'),round(dist)))
                    ev.append((dun,c[5],c[4],big(c[5],c[4]),t,r,st))
    return ev
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(g+'/realm*')) if glob.glob(r+'/events.tsv.gz')]
    with Pool(8) as p: E=[e for q in p.map(one,rs) for e in q]
    print('读完的关键读条',len(E),collections.Counter(e[3] for e in E))
    for k in('脚踢','风剪','反制'): print(k,collections.Counter(s[1] for e in E for s in e[6] if s[0]==k).most_common())
    print('至少一个闲着且够得着',sum(any(s[1]=='闲' for s in e[6]) for e in E))
    a=[e for e in E if not any(s[1]=='闲' for s in e[6])]
    print('没有闲的且够得着',len(a),'其中有打断浪费在按空',sum(any(s[1]=='冷却:按空' for s in e[6]) for e in a),'用在普通',sum(any(s[1]=='冷却:普通' for s in e[6]) for e in a))
    for (d,n,s,b),v in collections.Counter((e[0],e[1],e[2],e[3]) for e in E).most_common(40):
        q=[e for e in E if e[1]==n and e[2]==s]; print(v,d,n,s,S[int(s)]['name'],b,AV.get((n,s),0),'有闲',sum(any(x[1]=='闲' for x in e[6]) for e in q))
