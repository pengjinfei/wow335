import gzip,sys,re
f,t0,t1=sys.argv[1],int(sys.argv[2])*1000,int(sys.argv[3])*1000
P={'1176':'T','1177':'P','1178':'R','1179':'M','1180':'S'}
for line in gzip.open(f,'rt'):
    c=line.rstrip('\n').split('\t')
    t=int(c[0])
    if t<t0 or t>t1: continue
    ty=c[1]
    if ty=='state' and c[7].startswith('resource:') and c[2] in P:
        m=re.search(r'hp=(\d+)/(\d+).*power=(\d+)/(\d+).*casting=(\d+)',c[7])
        hp=int(m[1])*100//int(m[2]); pw=int(m[3])*100//max(1,int(m[4]))
        print(t//1000, 'RES', P[c[2]], f'hp{hp}', f'pw{pw}', 'cast'+m[5])
    elif ty=='damage' and c[3] in P:
        print(t//1000,'DMG',P[c[3]],'from',c[5],c[4],c[6])
    elif ty=='spell' and c[2] in P and c[2]=='1177':
        print(t//1000,'SPELL',P[c[2]],'->',P.get(c[3],c[3]),c[4])
    elif ty=='death':
        print(t//1000,'DEATH',P.get(c[2],c[2]),c[7][:80])
    elif ty=='state' and 'unit:' in c[7] and c[5] in('34928','35046','35048','35037'):
        m=re.search(r'hp=(\d+)/(\d+).*casting=(\d+)',c[7]); print(t//1000,'UNIT',c[5],int(m[1])*100//int(m[2]),'cast',m[3])
