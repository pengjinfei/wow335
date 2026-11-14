import gzip,sys
P={1141,1142,1143,1144,1145}
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f'realm{n}/events.tsv.gz','rt')]
first={};last={};ent={};dmgto={}
for r in rows:
    t=int(r[0]);s=int(r[2]);d=int(r[3])
    if r[1] in('damage','spell') and r[5]!='0' and s not in P:
        ent[s]=r[5]; first.setdefault(s,t); last[s]=t
    if r[1]=='damage' and d not in P and s in P: dmgto[d]=dmgto.get(d,0)+int(r[6]); first.setdefault(d,t); last[d]=max(last.get(d,0),t)
for s in sorted(first,key=first.get):
    if last[s]>=a and first[s]<=b: print(f'enemy {s:>4} entry {ent.get(s,"?"):>6} active {first[s]/1000:7.1f}-{last[s]/1000:7.1f}s  dmg_taken {dmgto.get(s,0)}')
