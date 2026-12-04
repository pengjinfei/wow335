# Probe static LOS priest->tank for every priest decision tick in the Krystallus window, then tabulate vs engine.
import gzip,math,os,sys,time,re,json,collections
LOG='/tmp/wow335-worldserver-los-probe-1116.log'
ticks=[]
for n in range(1,6):
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f'realm{n}/events.tsv.gz','rt')]
    E=[int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage')]
    T0=E[0];T1=min(T0+140000,max(int(r[0]) for r in rows if r[1]=='damage' and r[5]=='27977'))
    pos=tank=None;alive=True
    for r in rows:
        t=int(r[0])
        if not T0+3000<=t<=T1: continue
        if r[1]=='death' and r[2]=='1141': alive=False
        if r[1]=='state' and r[7].startswith('pos:'):
            p=tuple(map(float,r[7][4:].split(',')[:3]))
            if r[2]=='1142': pos=p
            if r[2]=='1141': tank=p
        if r[1]=='state' and r[2]=='1142' and r[7].startswith('heal_actions:0') and pos and tank and alive:
            nc=any(k in r[7] for k in('loot','mount state','A:follow','suggest'))
            ticks.append((n,(t-T0)/1000,nc,pos,tank))
key=lambda p,q:tuple(round(v,1) for v in p+q)
uniq={key(p,q):None for _,_,_,p,q in ticks}
fd=os.open('/tmp/ac_world_fifo',os.O_WRONLY|os.O_NONBLOCK)
for k in uniq:
    os.write(fd,('raidtest los 599 %.1f %.1f %.1f %.1f %.1f %.1f\n'%k).encode()); time.sleep(0.05)
os.close(fd); time.sleep(3)
pat=re.compile(r'from=\(([-\d.]+),([-\d.]+),([-\d.]+)\) to=\(([-\d.]+),([-\d.]+),([-\d.]+)\) dist2d=[\d.]+ los=(\w+)')
res={}
for l in open(LOG,errors='ignore'):
    m=pat.search(l)
    if m: res[tuple(round(float(v),1) for v in m.groups()[:6])]=m[7]=='true'
miss=0;C=collections.Counter()
for n,s,nc,p,q in ticks:
    k=key(p,q); r=res.get(k)
    if r is None: miss+=1; continue
    C[(r,nc)]+=1
print('ticks',len(ticks),'unique',len(uniq),'missing',miss)
for los in (True,False):
    c,ncc=C[(los,False)],C[(los,True)]
    print(f'los={los}: combat {c} noncombat {ncc} -> noncombat {100*ncc//max(1,c+ncc)}%')
# realm3 timeline
print('realm3 los-false ticks by 10s:',collections.Counter(int(s//10)*10 for n,s,nc,p,q in ticks if n==3 and res.get(key(p,q))==False))
