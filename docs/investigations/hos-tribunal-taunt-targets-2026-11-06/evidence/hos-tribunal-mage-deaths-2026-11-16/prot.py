import sys,gzip,glob,collections,re
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
TAUNT={'62124','31789','20271'}  # hand of reckoning, righteous defense; judgement for touch
init=collections.Counter(); firstdmg=collections.Counter(); firsthit=collections.Counter()
lag_tank=[]; lag_mage=[]; firstdmg_lag=collections.defaultdict(list); n=0
hit_before_tank=collections.Counter(); tank_never=0
for f in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    spawn={}
    for r in rows:
        t=int(r[0])
        if r[1]=='state' and r[7].startswith('creature_engage') and r[5]=='27983' and r[2] not in spawn:
            spawn[r[2]]=dict(t=t,victim=R.get(r[3],r[3]),fd=None,fh=None,tank=None,hits=[])
    for r in rows:
        t=int(r[0]); a,b=r[2],r[3]
        if b in spawn and a in R and t>=spawn[b]['t']:
            s=spawn[b]
            if r[1]=='damage' and s['fd'] is None: s['fd']=(R[a],t-s['t'])
            if a=='1141' and s['tank'] is None and r[1] in('damage','spell'): s['tank']=t-s['t']
        if a in spawn and b in R and r[1]=='damage' and t>=spawn[a]['t']:
            s=spawn[a]
            if s['fh'] is None: s['fh']=(R[b],t-s['t'])
            s['hits'].append((t-s['t'],R[b]))
    for p,s in spawn.items():
        n+=1; init[s['victim']]+=1
        if s['fd']: firstdmg[s['fd'][0]]+=1; firstdmg_lag[s['fd'][0]].append(s['fd'][1])
        if s['fh']: firsthit[s['fh'][0]]+=1
        if s['tank'] is None: tank_never+=1
        else: lag_tank.append(s['tank'])
        tk=s['tank'] if s['tank'] is not None else 1e9
        for who in {v for dt,v in s['hits'] if dt<tk}: hit_before_tank[who]+=1
med=lambda x: sorted(x)[len(x)//2] if x else None
print('protectors',n)
print('engage victim at spawn',dict(init))
print('first member to damage it',dict(firstdmg),{k:med(v) for k,v in firstdmg_lag.items()},'ms median')
print('first member it damages',dict(firsthit))
print('tank first touches it: median ms',med(lag_tank),'p75',sorted(lag_tank)[3*len(lag_tank)//4],'never',tank_never)
print('members hit before tank touched it',dict(hit_before_tank))
