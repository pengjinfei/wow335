import sys,gzip,collections
SP={'31789':'righteous defense','62124':'hand of reckoning','48827':'avenger shield','48819':'consecration','53595':'hammer','61411':'shield of righteousness'}
c=collections.Counter(); waves=0; firstsp=collections.Counter(); rdon=collections.Counter()
for f in sys.argv[1:]:
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    ws=sorted({int(r[0]) for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')})
    casts=[(int(r[0]),SP[r[4]],r[3]) for r in rows if r[1]=='spell' and r[2]=='1141' and r[4] in SP and r[7].startswith('cast')]
    for w in ws:
        waves+=1
        win=[x for x in casts if w<=x[0]<=w+6000]
        for sp in {x[1] for x in win}: c[sp]+=1
        firstsp[win[0][1] if win else 'nothing']+=1
        for x in win:
            if x[1]=='righteous defense': rdon[x[2]]+=1
print('protector waves',waves); print('tank cast within 6 s of a wave (waves with it)',dict(c)); print('first tank spell in the wave',dict(firstsp)); print('RD target in wave start',dict(rdon))
