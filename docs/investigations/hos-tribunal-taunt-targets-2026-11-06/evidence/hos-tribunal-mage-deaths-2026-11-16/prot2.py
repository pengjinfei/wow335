import sys,gzip,collections
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
cat=collections.Counter(); mdmg=collections.Counter(); tankvic=collections.Counter(); ages=[]
for f in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    prot={r[2]:int(r[0]) for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')}
    touched={}; last={}; tv=None; dealt=collections.defaultdict(list)
    for r in rows:
        t=int(r[0]); a,b=r[2],r[3]
        if r[1]=='state' and a=='1141' and r[7].startswith('tank_state:'):
            tv=b if b in prot else ('other' if b!='0' else 'none')
        if b in prot and a in R and r[1]=='damage': dealt[b].append((t,R[a],int(r[6])))
        if b in prot and a=='1141' and r[1] in('damage','spell'): touched.setdefault(b,t)
        if a in prot and b in R and r[1]=='damage':
            v=R[b]
            if v=='mage': mdmg['touched' if a in touched else 'untouched']+=int(r[6])
            if v=='mage' and last.get(a)!='mage':
                ages.append(t-prot[a])
                if a not in touched: k='tank never touched it yet'
                elif tv==a: k='tank currently on it'
                else: k='tank touched it before, now on another'
                cat[k]+=1; tankvic['tank on '+('this' if tv==a else tv if tv in('none','other') else 'another protector' if tv in prot else '?')]+=1
            last[a]=v
print('switches onto mage',sum(cat.values())); print(dict(cat)); print(dict(tankvic))
a=sorted(ages); print('protector age at switch ms: p25 %d median %d p75 %d'%(a[len(a)//4],a[len(a)//2],a[3*len(a)//4]))
print('damage to mage from protectors (touched by tank before / not)',dict(mdmg))
