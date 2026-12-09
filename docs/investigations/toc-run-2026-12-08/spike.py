import gzip,sys,glob,os,re
NT={'1177':'P','1178':'R','1179':'M','1180':'S'}
MAXHP={'1177':17050,'1178':18524,'1179':16473,'1180':17239}
SRC={'34928'}
for d in sys.argv[1:]:
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    ev=[]; mem=None; pal=False; deaths=[]
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]=='state' and 'unit:' in c[7] and '/485316' in c[7]: pal=True
        if c[1]=='damage' and c[3] in NT and c[5] not in ('0',) :
            ent=c[5]
            if ent=='34928' or (len(ent)==5 and 35020<=int(ent)<=35060):
                ev.append((int(c[0]),c[3],int(c[6])))
        if c[1]=='death' and c[2] in NT: deaths.append((int(c[0])//1000,NT[c[2]]))
    if not pal: continue
    worst=[]
    for p in NT:
        e=[(t,a) for t,q,a in ev if q==p]
        best=0
        for i,(t,a) in enumerate(e):
            s=sum(a2 for t2,a2 in e[i:] if t2-t<=3000)
            best=max(best,s)
        worst.append(f"{NT[p]}{best*100//MAXHP[p]}")
    print(os.path.basename(d),f.split('/')[-2],' '.join(worst),'deaths',[x for x in deaths])
