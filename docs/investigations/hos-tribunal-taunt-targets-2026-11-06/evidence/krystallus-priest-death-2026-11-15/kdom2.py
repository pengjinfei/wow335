import gzip,sys,glob,os,collections
R={1141:'tank',1142:'priest',1143:'rogue',1144:'mage',1145:'shaman'};M=set(map(str,R))
tot=collections.Counter();spells=collections.Counter()
for d in sys.argv[1:]:
  for rf in sorted(glob.glob(f'{d}/realm*/events.tsv.gz')):
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(rf,'rt')]
    T=[int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage')]
    if not T: continue
    T0=T[0];kd=[int(r[0]) for r in rows if r[1]=='damage' and r[5]=='27977'];T1=max(kd)
    win=lambda t:T0<=t<=T1+5000
    sh=oth=0;last={}
    for r in rows:
      if win(int(r[0])) and r[1]=='damage' and r[2] in M and r[3] in M and r[2]!=r[3]:
        spells[r[4]]+=int(r[6])
        if r[4]=='61547': sh+=int(r[6])
        else: oth+=int(r[6])
      if r[1]=='damage' and r[3] in M: last[r[3]]=(r[2],r[4],r[5])
      if win(int(r[0])) and r[1]=='death' and r[2] in M:
        s,sp,e=last.get(r[2],('?','?','?'))
        tot['death_'+('shatter' if sp=='61547' else ('member_other' if s in M else f'npc{e}'))]+=1
    deaths={r[2] for r in rows if win(int(r[0])) and r[1]=='death' and r[2] in M}
    tot['wipe']+=len(deaths)==5;tot['fights']+=1
    print(os.path.basename(d).split('-full')[0][4:],rf.split('/')[-2],'WIPE' if len(deaths)==5 else 'ok','shatter_ff',sh,'other_ff',oth)
print(dict(tot));print('member->member by spell',spells.most_common(8))
