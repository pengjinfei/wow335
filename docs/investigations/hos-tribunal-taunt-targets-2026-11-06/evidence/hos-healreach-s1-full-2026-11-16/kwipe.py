import gzip,sys,collections,re
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(sys.argv[1],'rt')]
T0=min(int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage'))
lo,hi=T0-10000,T0+300000
ent={}
for r in rows:
    if r[1] in('damage','spell') and r[5]!='0': ent.setdefault(r[2],r[5])
print('T0',T0)
for r in rows:
    t=int(r[0])
    if not lo<=t<=hi: continue
    s=(t-T0)/1000
    if r[1]=='death': print(f'{s:7.1f} DEATH {R.get(r[2],r[2])}')
    if r[1]=='state' and r[7].startswith('creature_engage'): print(f'{s:7.1f} engage {r[5]} {r[7][:90]}')
# per 5s bins: dmg taken by tank by source entry, heals on tank by healer, hp, priest/shaman mana
B=collections.defaultdict(lambda:collections.Counter())
for r in rows:
    t=int(r[0])
    if not lo<=t<=hi: continue
    b=int((t-T0)//5000)*5
    if r[1]=='damage' and r[3] in R: B[b][(R[r[3]],'in',ent.get(r[2],r[2]) if r[4]!='61547' else 'SHATTER')]+=int(r[6])
    if r[1]=='state' and r[7].startswith('heal:'): pass
    if r[1]=='state' and r[7].startswith('resource:') and r[2] in R:
        m=re.search(r'hp=(\d+)/(\d+) power_type=\d power=(\d+)/(\d+) in_combat=(\w+) alive=(\w+) casting=(\d+)',r[7])
        B[b][(R[r[2]],'hp%')]=int(m[1])*100//int(m[2]); B[b][(R[r[2]],'mp%')]=int(m[3])*100//max(1,int(m[4]))
        if m[7]!='0': B[b][(R[r[2]],'cast:'+m[7])]+=1
for b in sorted(B):
    c=B[b];print(f'--- {b:4d}s', ' '.join(f"{k[0]}:hp{c[(k[0],'hp%')]}/mp{c[(k[0],'mp%')]}" for k in [(x,) for x in R.values()]))
    for k,v in sorted(c.items()):
        if k[1]=='in': print('     ',k,v)
