import gzip,sys,re,glob,os
R={1141:'tank',1142:'priest',1143:'rogue',1144:'mage',1145:'shaman'}
N={'Wxiwgdanfive':'tank','Wxiwgdbnfive':'priest','Wxiwgdcnfive':'rogue','Wxiwgddnfive':'mage','Wxiwgdenfive':'shaman'}
for d in sys.argv[1:]:
  for rf in sorted(glob.glob(f'{d}/realm*/events.tsv.gz')):
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(rf,'rt')]
    T=[int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage')]
    if not T: print(os.path.basename(d)[:22],rf.split('/')[-2],'no krystallus');continue
    T0=T[0];end=T0+300000
    bossdead=[int(r[0]) for r in rows if r[1]=='death' and int(r[0])>=T0 and r[2] not in map(str,R) and False]
    out=[]
    for r in rows:
      t=int(r[0])
      if not(T0-5000<=t<=end):continue
      if r[1]=='state' and r[7].startswith('creature_engage') and r[5]!='27977':
        m=re.search(r'victim=(\S+).*pos=(\S+).*spawn_id=(\d+)',r[7])
        out.append(f'  +{(t-T0)/1000:6.1f} engage {r[5]} sp={m.group(3)} on {N.get(m.group(1),m.group(1))} at {m.group(2)}')
      if r[1]=='death' and int(r[2]) in R:
        out.append(f'  +{(t-T0)/1000:6.1f} DEATH {R[int(r[2])]} killer={r[3]} {r[7][15:60]}')
    dead={x for x in out if 'DEATH' in x}
    print(os.path.basename(d)[:22],rf.split('/')[-2],'K@',T0//1000, 'adds' if any('engage' in x for x in out) else '')
    # dedupe engages per spawn
    seen=set()
    for x in out:
      k=x.split('sp=')[1].split()[0] if 'sp=' in x else x
      if k in seen:continue
      seen.add(k);print(x)
