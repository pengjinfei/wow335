import gzip,sys,glob,os,re
NT={'1177':'P','1178':'R','1179':'M','1180':'S'}
for d in sys.argv[1:]:
  agg=[0,0,0,0,0]
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    t0=t1=None; rows=[]
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]=='state' and 'unit:' in c[7] and '/485316' in c[7]:
            t=int(c[0]); t0=t0 or t; t1=t
        rows.append(c)
    if not t0: continue
    below=tot=0; hps=[]; wand=pen=0
    for c in rows:
        t=int(c[0])
        if not (t0<=t<=t1): continue
        if c[1]=='state' and c[7].startswith('resource:') and c[2] in NT and 'alive=true' in c[7]:
            m=re.search(r'hp=(\d+)/(\d+)',c[7]); h=int(m[1])*100/int(m[2]); tot+=1; hps.append(h); below+= h<70
        if c[1]=='spell' and c[2]=='1177':
            if c[4]=='5019': wand+=1
            if c[4]=='53007' and c[3] in NT: pen+=1
    print(os.path.basename(d),f.split('/')[-2],'avgNT',round(sum(hps)/len(hps)),'below70',round(100*below/tot),'%','wand',wand,'penNT',pen)
