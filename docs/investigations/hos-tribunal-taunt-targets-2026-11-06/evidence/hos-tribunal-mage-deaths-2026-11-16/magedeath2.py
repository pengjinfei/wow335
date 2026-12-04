import sys,gzip,collections
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
healto=collections.Counter(); magecasts=collections.Counter(); hasdef=0; N=0; mhp=[]; dist=[]
DEF={'45438':'ice block','42917':'frost nova','1953':'blink','55342':'mirror image','43039':'ice barrier','12051':'evocation','66':'invisibility','43020':'mana shield','31687':'water elemental','12472':'icy veins'}
import re
for f in sys.argv[2:]:
    fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
    if not fs: continue
    T0,T1=fs[0][0],fs[0][1]
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
    d=[int(r[0]) for r in rows if r[1]=='death' and r[2]=='1144' and T0<=int(r[0])<=T1+3000]
    if not d: continue
    td=d[0]; N+=1; used=set(); pos={}
    for r in rows:
        t=int(r[0])
        if r[1]=='state' and r[7].startswith('pos:') and td-10000<=t<=td: pos.setdefault(r[2],[]).append(tuple(map(float,r[7][4:].split(','))))
        if not td-10000<=t<=td: continue
        if r[1]=='state' and r[7].startswith('heal:') and r[2] in R and r[3] in R: healto[(R[r[2]],R[r[3]])]+=1
        if r[1]=='spell' and r[2]=='1144' and r[7].startswith('cast'):
            magecasts[DEF.get(r[4],r[4])]+=1
            if r[4] in DEF: used.add(DEF[r[4]])
        if r[1]=='state' and r[2]=='1144' and r[7].startswith('resource:'):
            m=re.search(r'hp=(\d+)/(\d+)',r[7]); mhp.append(int(m[2]))
    hasdef+=bool(used & {'ice block','frost nova','blink','ice barrier','mirror image'})
    if '1142' in pos and '1144' in pos:
        import math
        dist.append(sum(math.dist(a[:2],b[:2]) for a,b in zip(pos['1142'],pos['1144']))/min(len(pos['1142']),len(pos['1144'])))
print('mage deaths',N,'mage max hp',max(mhp))
print('heals landed in last 10 s (healer, target):',sorted(healto.items(),key=lambda x:-x[1]))
print('mage casts in last 10 s:',dict(magecasts),'deaths with any defensive cast',hasdef)
d=sorted(dist); print('priest-mage distance median %.1f p75 %.1f max %.1f'%(d[len(d)//2],d[3*len(d)//4],d[-1]))
