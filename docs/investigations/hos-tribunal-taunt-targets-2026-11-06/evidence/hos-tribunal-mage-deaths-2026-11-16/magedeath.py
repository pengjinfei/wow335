import sys,gzip,collections,re
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
N=0; src=collections.Counter(); nprot=collections.Counter(); heal=[]; healer_state=collections.Counter(); first=collections.Counter(); wiped=collections.Counter(); hp10=[]
NAME={'27983':'protector','27984':'stormcaller','27985':'golem','0':'boss/other'}
for f in sys.argv[2:]:
    fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
    if not fs: continue
    T0,T1=fs[0][0],fs[0][1]
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    d=[int(r[0]) for r in rows if r[1]=='death' and r[2]=='1144' and T0<=int(r[0])<=T1+3000]
    if not d: continue
    td=d[0]; N+=1
    deaths=[r[2] for r in rows if r[1]=='death' and T0<=int(r[0])<=T1+3000]
    first['mage first' if deaths[0]=='1144' else 'someone before']+=1
    wiped['wipe' if len(set(deaths))>=5 else 'no wipe']+=1
    ps=set(); h=0; dmg=0
    for r in rows:
        t=int(r[0])
        if not td-10000<=t<=td: continue
        if r[1]=='damage' and r[3]=='1144':
            src[NAME.get(r[5],r[5])]+=int(r[6]); dmg+=int(r[6])
            if r[5]=='27983': ps.add(r[2])
        if r[1]=='state' and r[3]=='1144' and r[7].startswith('heal:'): h+=1
        if r[1]=='state' and r[2]=='1142' and r[7].startswith('heal_strategies:0:'):
            st=r[7].split('Strategies:',1)[1]; healer_state['nc' if ' nc,' in ' '+st+',' else 'dead' if ' dead,' in ' '+st+',' else 'combat']+=1
    nprot[len(ps)]+=1; heal.append(h); hp10.append(dmg)
print('Tribunal fights where the mage died',N, dict(first), dict(wiped))
tot=sum(src.values()); print('damage to mage in last 10 s by source',{k:f'{100*v/tot:.0f}%' for k,v in src.most_common()})
print('distinct protectors hitting the mage in last 10 s',sorted(nprot.items()))
print('heals landed on mage in last 10 s: median',sorted(heal)[len(heal)//2],'zero in',sum(1 for x in heal if x==0))
print('mage damage taken last 10 s median',sorted(hp10)[len(hp10)//2])
print('priest engine samples last 10 s',dict(healer_state))
