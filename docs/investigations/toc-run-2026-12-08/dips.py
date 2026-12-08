import gzip,sys,glob,re,collections
# per batch: dips below 30% hp (distinct episodes) for non-tanks, by segment
P={'1177':'P','1178':'R','1179':'M','1180':'S'}
def seg(t,palmem):
    if t<170: return 'joust'
    if t<330: return 'champ'
    if palmem and palmem[0]<=t<=palmem[1]: return 'memory'
    if t<620: return 'argent'
    return 'BK'
for d in sys.argv[1:]:
  cnt=collections.Counter(); who=collections.Counter()
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    rows=[]; mt=[]
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t')
        if c[1]=='state' and 'unit:' in c[7] and '/485316' in c[7]: mt.append(int(c[0])//1000)
        if c[1]=='state' and c[2] in P and c[7].startswith('resource:'):
            m=re.search(r'hp=(\d+)/(\d+)',c[7]); rows.append((int(c[0])//1000,c[2],int(m[1])*100//int(m[2])))
    pm=(min(mt),max(mt)) if mt else None
    low={}
    for t,g,h in rows:
        if 0<h<30 and not low.get(g):
            low[g]=True; s=seg(t,pm); cnt[s]+=1; who[(s,P[g])]+=1
        elif h>=60: low[g]=False
  print(d,dict(cnt),dict(who))
