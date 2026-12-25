# 斯拉德兰：击杀用时、最低血量、每个缠绕的存活秒数与没掉血的秒数
import gzip,re,sys,collections
for r in sys.argv[1:]:
    t0=None;bid=None;W=collections.defaultdict(list);end=None;last=None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if t0 is None:
            if 'spawn_id=127042 ' in l and 'creature_engage' in l: t0=t;bid=c[2]
            continue
        if t-t0>120: break
        m=re.match(r'unit:pos=\S+ o=\S+ hp=(\d+)/(\d+) alive=(\w+)',c[7])
        if m and c[2]==bid: last=(round(t-t0),round(100*int(m[1])/int(m[2])),m[3])
        if m and c[2]==bid and m[3]=='false' and end is None: end=t-t0
        if m and c[5]=='29742' and m[3]=='true': W[c[2]].append((t,int(m[1])))
    idle=0;life=[]
    for w,x in W.items():
        life.append(round(x[-1][0]-x[0][0])+1); idle+=sum(1 for a,b in zip(x,x[1:]) if a[1]==b[1])
    print(r,'用时',end and round(end),'末',last,'缠绕',len(W),'存活秒',sorted(life,reverse=True)[:8],'没掉血秒',idle)
