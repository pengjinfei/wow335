# Priest position and OK actions per tick around the Krystallus pull, per realm.
import gzip,sys,math,re
n=sys.argv[1]; lo,hi=float(sys.argv[2]),float(sys.argv[3])
rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f'realm{n}/events.tsv.gz','rt')]
T0=[int(r[0]) for r in rows if r[1]=='state' and r[5]=='27977' and r[7].startswith('creature_engage')][0]
pos={};last=None;acts=[]
for r in rows:
    t=int(r[0]);s=(t-T0)/1000
    if not lo<=s<=hi: continue
    if r[1]=='state' and r[7].startswith('pos:'): pos[r[2]]=tuple(map(float,r[7][4:].split(',')[:3]))
    if r[1]=='state' and r[2]=='1142' and r[7].startswith('heal_actions'):
        acts+=[a for a in re.findall(r'A:([^|]+?) - OK',r[7])]
        if r[7].startswith('heal_actions:0') or True:
            p=pos.get('1142');q=pos.get('1141')
            if p and q and (last is None or math.dist(p,last)>0.5 or acts):
                print(f'{s:6.1f} pri=({p[0]:.1f},{p[1]:.1f},{p[2]:.1f}) dTank={math.dist(p,q):.1f} dz={q[2]-p[2]:.1f} OK={sorted(set(acts))}')
                last=p
            acts=[]
