import gzip,sys,re,glob,os
P={'1176':'T','1177':'P','1178':'R','1179':'M','1180':'S'}
for d in sys.argv[1:]:
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    mem=None; t0=None; t1=None; dmg={}; hp={}; ents={}
    rows=[]
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]=='state' and 'unit:' in c[7] and '/485316' in c[7]:
            mem=c[2]; t=int(c[0]); t0=t0 or t; t1=t; ents[c[5]]=1
        rows.append(c)
    if not mem: continue
    for c in rows:
        if c[1]=='damage' and c[3]==mem and c[2] in P:
            dmg[P[c[2]]]=dmg.get(P[c[2]],0)+int(c[6])
    dur=(t1-t0)/1000
    tot=sum(dmg.values())
    print(os.path.basename(d),f.split('/')[-2],list(ents),'dur',round(dur),'tot',tot,'dps',round(tot/max(dur,1)),{k:round(v/max(dur,1)) for k,v in sorted(dmg.items())})
