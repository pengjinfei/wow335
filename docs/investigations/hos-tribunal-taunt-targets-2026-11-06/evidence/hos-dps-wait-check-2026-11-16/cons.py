"""Consecration gaps in Tribunal and what the tank was doing when it was off cooldown."""
import sys,gzip,re,collections
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
gaps=[]; state=collections.Counter(); moving=collections.Counter(); winner=collections.Counter()
for f in sys.argv[2:]:
    fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
    if not fs: continue
    T0,T1=fs[0][0],fs[0][1]
    allrows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    life={}
    for r in allrows:
        if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn'): life[r[2]]=[int(r[0]),10**12]
        if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_death') and r[2] in life: life[r[2]][1]=int(r[0])
    alive=lambda t: any(a<=t<b for a,b in life.values())
    rows=[]
    for r in allrows:
        if r[2]!='1141': continue
        m=re.match(r'tank_actions:(\d+):',r[7])
        if m and m[1]!='0' and rows and rows[-1][7].startswith('tank_actions:0:') and rows[-1][0]==r[0]:
            rows[-1][7]+=r[7][m.end():]; continue
        rows.append(r)
    casts=[int(r[0]) for r in rows if r[1]=='spell' and r[4]=='48819' and r[7].startswith('cast') and T0<=int(r[0])<=T1]
    gaps+=[b-a for a,b in zip(casts,casts[1:]) if all(alive(x) for x in range(a,b,1000))]
    for r in rows:
        t=int(r[0])
        if not T0<=t<=T1 or r[1]!='state': continue
        last=max([c for c in casts if c<=t],default=T0-9000)
        if t-last<8500: continue  # on cooldown
        if not any(a<=t<b for a,b in life.values()): continue  # protectors alive only
        if r[7].startswith('tank_state:'):
            m=re.search(r'moving=(\w+)',r[7]); moving[m[1]]+=1
            m=re.search(r'melee=(\w+)',r[7]); state['in melee' if m[1]=='true' else 'not in melee']+=1
        if r[7].startswith('tank_actions:0:'):
            m=re.search(r'A:([^|]+?) - OK',r[7]); winner[m[1] if m else 'no OK action']+=1
            c=re.search(r'A:consecration - (\w+)',r[7]); winner['consecration result '+(c[1] if c else 'not pushed')]+=1
g=sorted(gaps); print('consecration gaps s: p25 %.1f median %.1f p75 %.1f (cooldown 8)'%(g[len(g)//4]/1000,g[len(g)//2]/1000,g[3*len(g)//4]/1000))
print('samples with consecration off cooldown: moving',dict(moving),dict(state))
print('action that ran instead / consecration result:',winner.most_common(14))
