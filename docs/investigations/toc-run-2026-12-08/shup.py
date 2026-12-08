import gzip,sys,glob,os
NT={'1177':'P','1178':'R','1179':'M','1180':'S','1176':'T'}
for d in sys.argv[1:]:
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    t0=t1=None; rows=[]
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]=='state' and 'unit:' in c[7] and '/485316' in c[7]:
            t=int(c[0]); t0=t0 or t; t1=t
        if c[1]=='state' and c[4]=='48066' and c[2] in NT: rows.append((int(c[0]),c[2],c[7].startswith('aura:on')))
        if c[1]=='spell' and c[2]=='1177' and c[4]=='48066': rows.append((int(c[0]),'cast:'+c[3],None))
    if not t0: continue
    up={p:0 for p in NT}; on={p:None for p in NT}; casts=0
    for t,p,o in rows:
        if p.startswith('cast:'):
            if t0<=t<=t1: casts+=1
            continue
        if o and on[p] is None: on[p]=t
        if not o and on[p] is not None:
            up[p]+=max(0,min(t,t1)-max(on[p],t0)); on[p]=None
    for p in NT:
        if on[p] is not None: up[p]+=max(0,t1-max(on[p],t0))
    dur=t1-t0
    print(os.path.basename(d),f.split('/')[-2],'dur',dur//1000,'casts',casts,' '.join(f"{NT[p]}{up[p]*100//dur}" for p in NT))
