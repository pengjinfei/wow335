import gzip,sys,glob,os,collections,re
R={1141:'tank',1142:'priest',1143:'rogue',1144:'mage',1145:'shaman'};M=set(map(str,R))
pc=collections.Counter()
for d in sys.argv[1:]:
  for rf in sorted(glob.glob(f'{d}/realm*/events.tsv.gz')):
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(rf,'rt')]
    T=[int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage')]
    if not T: continue
    T0=T[0];T1=max(int(r[0]) for r in rows if r[1]=='damage' and r[5]=='27977')
    win=lambda t:T0<=t<=T1+5000
    hist=collections.defaultdict(list);seq=[]
    pos={}
    for r in rows:
      t=int(r[0])
      if r[1]=='state' and r[2]=='1142' and r[7].startswith('pos:'): pos[t]=r[7]
      if r[1]=='damage' and r[3] in M: hist[r[3]].append((t,r[2],r[4],r[5],int(r[6])))
      if win(t) and r[1]=='death' and r[2] in M:
        h=[x for x in hist[r[2]] if x[0]>=t-6000]
        c=collections.Counter()
        for x in h: c['shatter' if x[2]=='61547' else ('K' if x[3]=='27977' else ('ctl' if x[3]=='27966' else ('shard' if x[3] in('27973','27974') else 'oth'+x[3])))]+=x[4]
        seq.append((round((t-T0)/1000),R[int(r[2])],dict(c.most_common(3))))
    wipe=len({s[1] for s in seq})==5
    for s in seq:
      if s[1]=='priest': pc[max(s[2],key=s[2].get) if s[2] else '?']+=1
    if wipe or any(s[1]=='priest' for s in seq):
      print(os.path.basename(d).split('-full')[0][4:],rf.split('/')[-2],'WIPE' if wipe else 'ok')
      for s in seq: print('   ',s)
print('priest deaths by top source in last 6s:',dict(pc))
