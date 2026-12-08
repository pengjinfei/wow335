import gzip,sys,glob,os,collections
NT={'1177','1178','1179','1180'}
for d in sys.argv[1:]:
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    t0=t1=None; dm=[]
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]=='state' and 'unit:' in c[7] and '/485316' in c[7]:
            t=int(c[0]); t0=t0 or t; t1=t
        if c[1]=='damage' and c[3] in NT: dm.append((int(c[0]),c[4],int(c[6])))
    if not t0: continue
    dur=(t1-t0)/1000; s=collections.Counter()
    for t,sp,a in dm:
        if t0<=t<=t1: s[sp]+=a
    tot=sum(s.values())
    print(os.path.basename(d),f.split('/')[-2],'dur',round(dur),'nt_dps',round(tot/dur),' '.join(f"{k}:{round(v/dur)}" for k,v in s.most_common(6)))
