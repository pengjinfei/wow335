import sys,gzip,collections,re
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
c=collections.Counter(); rdres=collections.Counter(); first=[]; rdtarget=collections.Counter()
for f in sys.argv[2:]:
    fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
    if not fs: continue
    T0,T1=fs[0][0],fs[0][1]
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    for r in rows:
        if r[1]=='spell' and r[2]=='1141' and r[4]=='31789' and r[7].startswith('cast') and T0<=int(r[0])<=T1: rdtarget[r[3]]+=1
    td=next((int(r[0]) for r in rows if r[1]=='death' and r[2]=='1144' and T0<=int(r[0])<=T1+3000),None)
    if not td: continue
    rd=[int(r[0]) for r in rows if r[1]=='spell' and r[2]=='1141' and r[4]=='31789' and r[7].startswith('cast')]
    hit=[int(r[0]) for r in rows if r[1]=='damage' and r[3]=='1144' and r[5]=='27983' and td-10000<=int(r[0])<=td]
    start=hit[0] if hit else td
    prev=[t for t in rd if t<start]
    ready = not prev or start-prev[-1]>8000
    cast=[t for t in rd if start<=t<=td]
    c[('RD ready when protectors start on mage' if ready else 'RD on cooldown', 'cast before death' if cast else 'not cast')]+=1
    for r in rows:
        if r[1]=='state' and r[2]=='1141' and r[7].startswith('tank_actions') and start<=int(r[0])<=td:
            for m in re.finditer(r'A:(righteous defense[^|]*?) - (\w+)',r[7]): rdres[m.groups()]+=1
print(dict(c)); print('RD action results in that window',dict(rdres)); print('RD cast targets (guid) in Tribunal',rdtarget.most_common(8))
