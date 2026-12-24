# 盗贼换目标：dps assist 成功次数；被拦后 15 tick 内换目标且不再被拦（新规则生效的样子）；3 秒(约30 tick)内连续两次以上换
# 坦克：reach-leash 拒绝坦克时的连续段(>=20 条)
import glob,gzip,re,sys
from concurrent.futures import ProcessPoolExecutor
def j(r):
    m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read()); d=m[1] if m else '?'
    names={};tick=0;ok=[];ref=-99;took=0;rog=None;tk={};seg=[];last={}
    L=gzip.open(r+'Playerbots.txt.gz','rt',errors='replace')
    for l in L:
        if 'five' not in l[:60] and 'reach-leash' not in l: continue
        m=re.search(r'bot=(\w+) action=[\w ]+ target=(.*?) refused: (pack|anchor)',l)
        if m:
            if m[3]=='pack': ref=tick; rog=m[1]
            else:
                k=(m[1],m[2]);
                if k in last and tick-last[k][1]<8: last[k][1]=tick;last[k][2]+=1
                else:
                    if k in last and last[k][2]>=20: seg.append((k[1],last[k][2]))
                    last[k]=[tick,tick,1]
            continue
        n=l.split(' ',1)[0]
        if n[-5:-4]!='c' and not n.endswith('cnfive'): continue
        if 'AI Tick' in l: tick+=1
        elif 'A:dps assist - OK' in l:
            if tick-ref<=15: took+=1
            ok.append(tick)
    seg+=[(k[1],v[2]) for k,v in last.items() if v[2]>=20]
    fl=sum(1 for a,b,c in zip(ok,ok[1:],ok[2:]) if c-a<=30)
    return d,'/'.join(r.rstrip('/').split('/')[-2:]),len(ok),took,fl,seg
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'Playerbots.txt.gz')]
    with ProcessPoolExecutor(6) as p:
        for d,n,o,t,f,s in sorted(p.map(j,rs)): print(f'{d:6} {n:18} 换目标 {o:4} 被拦后换 {t:3} 连换 {f:3} 拴绳长段 {s[:6]}')
