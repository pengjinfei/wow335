import gzip,sys,collections
R={1141:'tank',1142:'priest',1143:'rogue',1144:'mage',1145:'shaman'}
for n in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f'realm{n}/events.tsv.gz','rt')]
    ent={}
    for r in rows:
        if r[1] in('damage','spell') and r[5]!='0': ent.setdefault(int(r[2]),int(r[5]))
    print(f'== realm{n}')
    for r in rows:
        if r[1] in('death','combat_start','combat_end') or (r[1]=='state' and ('boss' in r[7][:40] or 'phase=' in r[7][:20])):
            if r[1]=='death':
                k=int(r[3]);print(r[0],'death',R.get(int(r[2]),r[2]),'killer',k,'entry',ent.get(k),r[7][15:120])
            else: print(r[0],r[1],r[5],r[7][:100])
    # damage taken by victim in the 10s before each death, by source entry
    for r in rows:
        if r[1]!='death': continue
        t=int(r[0]);v=int(r[2]);c=collections.Counter()
        for d in rows:
            if d[1]=='damage' and int(d[3])==v and t-10000<=int(d[0])<=t: c[(ent.get(int(d[2]),int(d[2])),d[4])]+=int(d[6])
        print('  ',R.get(v),'last10s',c.most_common(5))
