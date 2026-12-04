import gzip,sys,math,collections,re,statistics as st
for n in range(1,6):
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f'realm{n}/events.tsv.gz','rt')]
    E=[int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage')]
    if not E: continue
    T0=E[0]; T1=max(int(r[0]) for r in rows if r[1]=='damage' and r[5]=='27977')
    T1=min(T1,T0+140000)
    pos={};D=[];Z=[];nc=0;tot=0;tp=[]
    healtank=sum(int(r[6]) for r in rows if r[1]=='state' and r[7].startswith('heal:') and r[2]=='1142' and r[3]=='1141' and T0<=int(r[0])<=T1)
    for r in rows:
        t=int(r[0])
        if not T0<=t<=T1: continue
        if r[1]=='state' and r[7].startswith('pos:'):
            pos[r[2]]=tuple(map(float,r[7][4:].split(',')[:3]))
            if r[2]=='1142' and '1141' in pos: D.append(math.dist(pos['1141'],pos['1142'])); Z.append(pos['1141'][2]-pos['1142'][2])
            if r[2]=='1141': tp.append(pos['1141'])
        if r[1]=='state' and r[2]=='1142' and r[7].startswith('heal_actions:0'):
            tot+=1; nc+= ('loot' in r[7] or 'mount' in r[7] or 'follow' in r[7])
    print(f'realm{n} dur={(T1-T0)/1000:.0f}s priest-tank d med={st.median(D):.1f} max={max(D):.1f} dz med={st.median(Z):.1f} '
          f'priest nc-ticks {nc}/{tot} heal->tank {healtank} tankpos med=({st.median(p[0] for p in tp):.0f},{st.median(p[1] for p in tp):.0f},{st.median(p[2] for p in tp):.0f})')
