import sys,gzip,collections,re
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
cons=collections.Counter(); casts=collections.Counter(); fights=0; secs=0; mana=[]
SP={'48819':'consecration','48827':'avenger shield','53595':'hammer of righteous','62124':'hand of reckoning','31789':'righteous defense','48952':'holy shield'}
for f in sys.argv[2:]:
    fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
    if not fs: continue
    T0,T1=fs[0][0],fs[0][1]; fights+=1; secs+=(T1-T0)/1000
    for l in gzip.open(f,'rt'):
        r=l.rstrip('\n').split('\t',7); t=int(r[0])
        if not T0<=t<=T1 or r[2]!='1141': continue
        if r[1]=='spell' and r[7].startswith('cast') and r[4] in SP: casts[SP[r[4]]]+=1
        if r[1]=='state' and r[7].startswith('tank_actions'):
            for m in re.finditer(r'A:(consecration|avenger\'s shield|hammer of the righteous|hand of reckoning|righteous defense) - (\w+)',r[7]): cons[m.groups()]+=1
        if r[1]=='state' and r[7].startswith('resource:'):
            m=re.search(r'power=(\d+)/(\d+)',r[7]); mana.append(100*int(m[1])//int(m[2]))
print('fights',fights,'fight s',round(secs))
print('casts per minute',{k:round(v/secs*60,1) for k,v in casts.items()})
print('action results',sorted(cons.items(),key=lambda x:-x[1])[:20])
m=sorted(mana); print('tank mana pct: p10 %d median %d'%(m[len(m)//10],m[len(m)//2]))
