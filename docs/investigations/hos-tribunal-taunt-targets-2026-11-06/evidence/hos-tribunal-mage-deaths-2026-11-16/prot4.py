import sys,gzip,collections
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
HOR,RD='62124','31789'
stay=[]; outcome=collections.Counter(); hor_cd=collections.Counter(); rd_cd=collections.Counter(); tank_dead=0
for f in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    prot={r[2] for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')}
    ev=[]  # (t, kind, prot, extra)
    for r in rows:
        t=int(r[0]); a,b=r[2],r[3]
        if r[1]=='damage' and a in prot and b in R: ev.append((t,'hit',a,R[b]))
        elif r[1]=='spell' and a=='1141' and r[4] in (HOR,RD) and r[7].startswith('cast'): ev.append((t,r[4],b,None))
        elif r[1]=='tribunal_add_death' or (r[1]=='state' and r[7].startswith('tribunal_add_death')): ev.append((t,'dead',a,None))
        elif r[1]=='death' and a=='1144': ev.append((t,'magedead',a,None))
        elif r[1]=='death' and a=='1141': ev.append((t,'tankdead',a,None))
    ev.sort(key=lambda e:e[0])
    last={}; open_={}; lasthor=-1e9; lastrd=-1e9
    for t,k,p,v in ev:
        if k==HOR: lasthor=t
        if k==RD: lastrd=t
        if k in(HOR,RD):
            for q,o in open_.items():
                if (k==HOR and p==q) or (k==RD and p=='1144'): o['taunted']=o.get('taunted') or k
        if k=='hit':
            if v=='mage' and last.get(p)!='mage':
                open_[p]=dict(t=t); hor_cd['ready' if t-lasthor>8000 else 'on cooldown']+=1; rd_cd['ready' if t-lastrd>8000 else 'on cooldown']+=1
            elif v!='mage' and p in open_:
                o=open_.pop(p); stay.append(t-o['t']); outcome[('back to '+v, 'taunted' if o.get('taunted') else 'no taunt')]+=1
            last[p]=v
        if k in('dead','magedead','tankdead'):
            for q in ([p] if k=='dead' else list(open_)):
                if q in open_:
                    o=open_.pop(q); stay.append(t-o['t']); outcome[(k if k!='dead' else 'protector died','taunted' if o.get('taunted') else 'no taunt')]+=1
s=sorted(stay); print('switches',len(s),'time on mage ms p25 %d median %d p75 %d'%(s[len(s)//4],s[len(s)//2],s[3*len(s)//4]))
for k,c in outcome.most_common(): print(c,k)
print('hand of reckoning at switch',dict(hor_cd),'righteous defense at switch',dict(rd_cd))
