"""Per protector: damage each member deals before the tank first touches it, and whether it later hits the mage."""
import sys,gzip,collections
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
groups=collections.defaultdict(lambda:[0,0]); pre=collections.Counter(); total=collections.Counter(); n=0
pre_mage_by=collections.defaultdict(lambda:[0,0]); lead=collections.defaultdict(lambda:[0,0])
for f in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    spawn={r[2]:int(r[0]) for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')}
    touch={}; dmg=collections.defaultdict(list); hitmage={}
    for r in rows:
        t=int(r[0]); a,b=r[2],r[3]
        if b in spawn and a=='1141' and r[1] in('damage','spell') and b not in touch: touch[b]=t
        if b in spawn and a in R and r[1]=='damage': dmg[b].append((t,R[a],int(r[6])))
        if a in spawn and b=='1144' and r[1]=='damage': hitmage.setdefault(a,t)
    for p,t0 in spawn.items():
        n+=1; tt=touch.get(p)
        if tt is None: continue
        early=collections.Counter(); first5=collections.Counter()
        for t,who,a in dmg[p]:
            total[who]+=a
            if t<tt: pre[who]+=a; early[who]+=a
            if t<tt+5000: first5[who]+=a
        # did it hit the mage at any point after tank touch?
        later=p in hitmage and hitmage[p]>=tt
        k='other DPS hit it before tank' if sum(v for w,v in early.items())>0 else 'nobody before tank'
        groups[k][0]+=1; groups[k][1]+=later
        km='mage hit it before tank' if early['mage']>0 else 'mage did not'
        pre_mage_by[km][0]+=1; pre_mage_by[km][1]+=later
        # tank lead over mage in first 5 s after touch
        ratio=first5['mage']/max(1,first5['tank'])
        kl='mage>=tank dmg in tank first 5 s' if ratio>=1 else 'mage<tank'
        lead[kl][0]+=1; lead[kl][1]+=later
print('protectors',n)
tot=sum(total.values()); print('damage dealt before tank first touch, share of all protector damage:', {k:f'{100*pre[k]/tot:.1f}%' for k in pre}, f'total {100*sum(pre.values())/tot:.1f}%')
for name,g in (('any DPS before tank',groups),('mage before tank',pre_mage_by),('mage vs tank damage in first 5 s after touch',lead)):
    print(name+':',{k:f'{v[1]}/{v[0]} ({100*v[1]/max(1,v[0]):.0f}%) later hit mage' for k,v in g.items()})
