import gzip,sys,re,glob,os
P={'1176','1177','1178','1179','1180'}
INT={'1766':'kick','2139':'cs','57994':'ws'}
for d in sys.argv[1:]:
  for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
    pal=None; mem=None; tsum=None; tend=None; ints={}; smite=0; hf=0; deaths=[]; palhp=[]; memstart=None;memend=None
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t'); t=int(c[0])//1000
        if c[1]=='state' and c[5]=='34928' and 'unit:' in c[7]:
            pal=c[2]
            m=re.search(r'hp=(\d+)/(\d+)',c[7]); palhp.append((t,int(m[1])*100//int(m[2])))
        if c[1]=='state' and 'unit:' in c[7] and c[2]!=pal and pal and c[5] not in('34928','0') and memstart is None and re.search(r'hp=4\d\d\d\d\d/485316',c[7]):
            mem=c[2]; memstart=t
        if mem and c[1]=='death' and c[2]==mem: memend=t
        if c[1]=='spell' and c[2] in P and c[4] in INT:
            k=(INT[c[4]], 'pal' if c[3]==pal else ('mem' if c[3]==mem else 'oth')); ints[k]=ints.get(k,0)+1
        if c[1]=='damage' and c[3] in P and c[4]=='67674': smite+=int(c[6])
        if c[1]=='damage' and c[3] in P and c[4] in('67676','66538'): hf+=int(c[6])
        if c[1]=='death' and c[2] in P: deaths.append(t)
    if not pal: continue
    print(os.path.basename(d), f.split('/')[-2], 'mem', memstart, memend, 'smite', smite, 'hf', hf, 'ints', dict(ints), 'deaths', [x for x in deaths if palhp and palhp[0][0]-5<=x<=palhp[-1][0]+5])
