import gzip,sys,glob,os,re,math
# ticks where healer ran "toc paletress range - OK" and moved < 1 yd over the next second
for d in sys.argv[1:]:
  tot=idle=0; per=[]
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    pos={}; ok=[]; i=0
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]!='state' or c[2]!='1177': continue
        t=int(c[0])//1000
        if c[7].startswith('pos:'):
            x,y=map(float,c[7][4:].split(',')[:2]); pos[t]=(x,y)
        elif 'toc paletress range - OK' in c[7]: ok.append(t)
    n=len(set(ok)); k=sum(1 for t in set(ok) if t in pos and t+1 in pos and math.dist(pos[t],pos[t+1])<1.0)
    tot+=n; idle+=k; per.append(f'{k}/{n}')
  print(d,'range OK ticks',tot,'idle(<1yd)',idle,per)
