from pathlib import Path
import gzip,sys,re,math
print('batch,realm,571,787,tank_min_x,steam_before_571,571_target,787_target,1205_spawns,corner')
for i in range(31,37):
 for f in sorted((Path(sys.argv[1])/f'r{i}').glob('realm*/events.tsv.gz')):
  packs={571:{126956,126957,126966},787:{126951,126952,126962},1205:{126913,126944}}
  seen=set();first={};tgt={};a=None;low=None;hits=0;roles={};corner=0
  for l in gzip.open(f,'rt'):
   t,k,s,d,p,e,v,x=l.rstrip('\n').split('\t',7);t=int(t)
   if x.startswith('tank_state:'):tank=s;roles[s]='T'
   if x.startswith('resource:') and 'power_type=3 ' in x:roles[s]='R'
   if x.startswith('heal_actions:'):roles[s]='H'
   if x.startswith('creature_engage:'):
    g=int(re.search(r'spawn_id=(\d+)',x)[1])
    if g in (126945,126946,126958) and a is None:a=t
    if g in (126964,126963,126953):a=None
    seen.add(g)
    for group,ids in packs.items():
     if g in ids and group not in first:first[group]=t;tgt[group]=roles.get(d,'D')
   if a and 571 not in first:
    if k=='damage' and p=='59141' and d==tank:hits+=1
    if x.startswith('pos:') and s==tank:
     px=float(x[4:].split(',')[0]);low=min(low or px,px)
   if x.startswith('pos:') and s==tank and math.dist((1286.7,-147,52.02),tuple(map(float,x[4:].split(','))))<=3:corner+=1
  print(i,f.parent.name,len(seen&packs[571]),len(seen&packs[787]),low,hits,tgt.get(571,''),tgt.get(787,''),len(seen&packs[1205]),corner,sep=',')
