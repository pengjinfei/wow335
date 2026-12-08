import gzip,sys,glob,os,collections
P={'1176':'T','1177':'P','1178':'R','1179':'M','1180':'S'}
tot=collections.Counter()
for d in sys.argv[1:]:
  bc=collections.Counter(); runs=0
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    runs+=1; ent={}; out=[]
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]=='state' and c[7].startswith('unit:'): ent[c[2]]=c[5]
        if c[1]=='damage' and c[2] not in P and c[5]!='0': ent.setdefault(c[2],c[5])
        if c[1]=='death' and c[2] in P:
            out.append((int(c[0])//1000,P[c[2]],ent.get(c[3],'?'+c[3])))
    for t,v,k in out:
        e=int(k) if k.isdigit() else 0
        cls='joust' if t<170 else ('argent-P' if e in (34928,) or 35020<=e<=35060 else ('argent-E' if e==35119 else ('BK' if e in (35451,35491,35564,35590,35545) or t>620 else ('champ' if t<330 else 'argent?'))))
        bc[cls]+=1
    print(os.path.basename(d),runs,'runs',dict(bc))
