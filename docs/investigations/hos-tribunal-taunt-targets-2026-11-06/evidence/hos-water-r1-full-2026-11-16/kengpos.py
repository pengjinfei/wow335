import gzip,math,collections
cell=collections.defaultdict(lambda:[0,0])
for n in range(1,6):
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f'realm{n}/events.tsv.gz','rt')]
    E=[int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage')]
    T0=E[0];T1=min(T0+140000,max(int(r[0]) for r in rows if r[1]=='damage' and r[5]=='27977'))
    pos=None;tank=None;alive=True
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
            d=math.dist(pos,tank); dz=tank[2]-pos[2]
            key=('dz>=10' if dz>=10 else 'dz5-10' if dz>=5 else 'dz<5', 'd>40' if d>40 else 'd30-40' if d>30 else 'd<30')
            cell[key][nc]+=1
for k in sorted(cell): c,nc=cell[k]; print(k,'combat',c,'noncombat',nc,f'{100*nc//max(1,c+nc)}%')
