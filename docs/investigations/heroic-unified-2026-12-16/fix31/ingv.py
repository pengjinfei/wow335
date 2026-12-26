# ingv.py <批次...> [-v]：英格瓦尔倒地（hp=1，约 20 秒打不到）期间每人：走动码数、离首领距离范围、血蓝起止、引擎；起身后 10 秒伤害与死亡；互换段（follow 与 ingvar 站位动作交替≥6）
import gzip,re,sys,collections,glob,os,math
from multiprocessing import Pool
U=re.compile(r'unit:pos=([-\d.]+),([-\d.]+),([-\d.]+) o=\S+ hp=(\d+)/(\d+) alive=(\w+)')
OFF={'frostfire bolt','fireball','frostbolt','arcane blast','lightning bolt','lava burst','mutilate','envenom','shield of righteousness','hammer of the righteous','scorch','living bomb','flame shock'}
A=re.compile(r"(\w+)five A:(.*?) - OK")
def one(r):
    down=up=None;B=[];pos=collections.defaultdict(list);res=collections.defaultdict(list);dmg=collections.Counter();de=[];heal=collections.Counter();eng=collections.Counter();end=None;last=None;tk=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;d=c[7]
        m=U.match(d)
        if m and c[5]=='23954':
            hp=int(m[4]); last=(float(m[1]),float(m[2]))
            if hp<=1 and down is None: down=t;B.append(last)
            elif down and up is None and hp>1: up=t
            if m[6]=='false' and end is None: end=t
        if d.startswith('pos:') and len(c[2])==4: 
            x=d[4:].split(',');pos[c[2]].append((t,float(x[0]),float(x[1])))
        if d.startswith('resource:') and len(c[2])==4: res[c[2]].append((t,d[9:]))
        if d.startswith('tank_state:') and 'tank=true' in d: tk.append((t,re.search(r'engine=(\d)',d)[1]))
        if c[1]=='damage' and len(c[3])==4 and not c[2].startswith('105'): dmg[(t,c[3])]+=int(c[6] or 0)
        if c[1]=='death' and len(c[2])==4: de.append((t,c[2]))
        if c[1]=='heal' and len(c[2])==4: heal[int(t)]+=int(c[6] or 0)
    H={};S=[];n=0;gaps=[0]
    for l in gzip.open(r+'/Playerbots.txt.gz','rt',errors='replace'):
        m=A.match(l)
        if not m: continue
        b,x=m[1][-2],m[2];k=x=='follow' or x.startswith('ingvar ');n+=1
        if x in OFF: gaps.append(n)
        h=H.setdefault(b,[None,0,0,0,collections.Counter(),0])   # 上个动作,交替数
        if k and h[0] and x!=h[0]:
            if not h[1]: h[5]=n
            h[1]+=1; h[4][x]+=1
        elif not k:
            if h[1]>=6: S.append((b,h[1],dict(h[4]),h[5],n))
            h[1]=0;h[4]=collections.Counter()
        h[0]=x if k else None
    if not down: return r,None
    # 段内（全队）有没有输出法术成功：没有=首领打不到的那段
    S=[(b,c,dict(o),'段内全队输出%d'%sum(i<=g<=j for g in gaps)) for b,c,o,i,j in S]
    e=(up or down+20)+4;o={}
    for b,p in pos.items():
        w=[q for q in p if down+2<=q[0]<=e]
        if len(w)<2: continue
        ds=[math.dist(q[1:],B[0]) for q in w]
        f=[x for x in res[b] if x[0]>=down];g=[x for x in res[b] if x[0]<=e]
        o[b]=dict(走=round(sum(math.dist(w[i][1:],w[i-1][1:]) for i in range(1,len(w)))),距=(round(min(ds)),round(max(ds)),round(ds[-1])),起=f[0][1][:60] if f else'',止=g[-1][1][:60] if g else'')
    return r,dict(down=down,up=up,end=end,倒地秒=round(e-down,1),人=o,起身后10秒伤害={b:sum(v for (s,x),v in dmg.items() if x==b and e<=s<e+10) for b in pos},死亡=[(round(t-e,1),b) for t,b in de if t>=down],引擎=''.join(x for t,x in tk if down<=t<=e),互换=S)
if __name__=='__main__':
    rs=[os.path.dirname(q) for b in sys.argv[1:] if b!='-v' for q in sorted(glob.glob(b+'/realm*/request.json')) if 'heroic-uk' in open(q).read()]
    with Pool(6) as p:
        for r,x in p.imap(one,rs):
            print(r,{k:v for k,v in (x or{}).items() if k not in('人','down','end','up')})
            if x and '-v' in sys.argv:
                for b in sorted(x['人']): print('   ',b,x['人'][b])
