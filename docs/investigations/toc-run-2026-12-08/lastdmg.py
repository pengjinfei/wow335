import gzip,sys,glob,os
P={'1176':'T','1177':'P','1178':'R','1179':'M','1180':'S'}
for f in sys.argv[1:]:
    last={}; ent={}; auras={}
    for line in gzip.open(f,'rt'):
        c=line.rstrip('\n').split('\t'); t=int(c[0])
        if c[1]=='state' and c[7].startswith('unit:'): ent[c[2]]=c[5]
        if c[1]=='state' and c[2] in P and c[4] in ('67882','67823') and c[7].startswith('aura:on'): auras.setdefault(c[2],[]).append(t//1000)
        if c[1]=='damage' and c[3] in P and c[6]!='0': last.setdefault(c[3],[]).append((t,c[5],c[4],int(c[6])))
        if c[1]=='death' and c[2] in P:
            w=[x for x in last.get(c[2],[]) if t-x[0]<=8000]
            print(f.split('/')[-3],f.split('/')[-2],t//1000,P[c[2]],'marked_at',[a for a in auras.get(c[2],[]) if t//1000-12<=a<=t//1000],' '.join(f"{(x[0]-t)/1000:+.1f}:{x[1]}/{x[2]}:{x[3]}" for x in w))
