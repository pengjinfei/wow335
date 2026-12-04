import sys,gzip,collections,re
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
c=collections.Counter(); low=collections.Counter(); N=0; before=[]
for f in sys.argv[2:]:
    fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
    if not fs: continue
    T0,T1=fs[0][0],fs[0][1]; N+=1
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    td=next((int(r[0]) for r in rows if r[1]=='death' and r[2]=='1144' and T0<=int(r[0])<=T1+3000),None)
    ib=[int(r[0]) for r in rows if r[1]=='spell' and r[2]=='1144' and r[4]=='45438' and r[7].startswith('cast')]
    mi=[int(r[0]) for r in rows if r[1]=='spell' and r[2]=='1144' and r[4]=='55342' and r[7].startswith('cast')]
    c['ice block cast in Tribunal']+=sum(T0<=t<=T1 for t in ib); c['ice block cast before Tribunal (same run)']+=sum(t<T0 for t in ib)
    c['mirror image in Tribunal']+=sum(T0<=t<=T1 for t in mi)
    if td:
        prev=[t for t in ib if t<td]
        before.append((td-prev[-1])/1000 if prev else None)
        # lowest hp samples before death
        hs=[(int(r[0]),int(re.search(r'hp=(\d+)/(\d+)',r[7])[1])) for r in rows if r[1]=='state' and r[2]=='1144' and r[7].startswith('resource:') and td-5000<=int(r[0])<td]
        low['had a sample under 20% hp in last 5 s' if any(h<0.2*15593 and h>0 for _,h in hs) else 'no sample under 20%']+=1
print('Tribunal fights',N,dict(c)); print('mage deaths: secs since previous ice block',before); print(dict(low))
