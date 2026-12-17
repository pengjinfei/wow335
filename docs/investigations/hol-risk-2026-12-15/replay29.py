"""Exercise the real decision on r28/6 snapshots with the observed positions and tank victims."""
import gzip,math,re,sys
from pathlib import Path
here=Path(__file__).resolve().parent
rows=[]
with gzip.open(Path(sys.argv[2])/'r28/realm6/events.tsv.gz','rt') as log:
    for line in log:
        t,k,s,d,p,e,v,x=line.rstrip('\n').split('\t',7)
        if int(t)>580500:break
        if k!='state':continue
        if x.startswith('resource:') and 'power_type=3 ' in x:rogue=s
        if x.startswith('tank_state:'):tank=s
        if 579270<=int(t)<=580370:rows.append((int(t),s,d,e,x))
cases=[]
for when in (579315,580314):
    frame=[(s,d,e,x) for t,s,d,e,x in rows if abs(t-when)<50]
    pos={s:tuple(map(float,x[4:].split(',')[:3])) for s,_,_,x in frame if x.startswith('pos:')}
    slag=[]
    for s,d,e,x in frame:
        if e!='28585' or not x.startswith('unit:pos=') or 'alive=true' not in x or 'combat=true' not in x:continue
        assert d!=rogue
        if d!=tank:continue
        hp,full=map(int,re.search(r'hp=(\d+)/(\d+)',x).groups())
        slag.append((*map(float,x.split()[0][9:].split(',')),100*hp/full))
    assert sum(h<=50 for _,_,_,h in slag)>=2
    print(when,'distance',round(math.dist(pos[rogue],pos[tank]),2),'cluster',[(round(math.dist(pos[rogue],a[:3]),2),round(a[3])) for a in slag])
    cases.append('{ Unit tank,rogue; Action a; HoLMeleeApproachMultiplier m{&rogue,nullptr,&tank};')
    for name,pt in [('rogue',pos[rogue]),('tank',pos[tank])]:
        cases.append(f'{name}.x={pt[0]}; {name}.y={pt[1]}; {name}.z={pt[2]};')
    for i,(x,y,z,h) in enumerate(slag):
        cases.append(f'Unit s{i}; s{i}.x={x}; s{i}.y={y}; s{i}.z={z}; s{i}.hp={h}; s{i}.entry=28585; s{i}.victim=&tank; tank.attackers.push_back(&s{i});')
    cases.append('for (auto* target:tank.attackers) {m.current=target;assert(m.GetValue(&a)=='+str(int(when==580314))+');} }')
test=(here/'test29.py').read_text().split('code = r"""')[1].split('"""\nwith tempfile')[0]
body=Path(sys.argv[1]).read_text()
body=body[body.index('float HoLMeleeApproachMultiplier::'):body.index('float HoLThreatMultiplier::')]
test=test.replace('""" + body + r"""',body).replace('float x=0, hp','float x=0, y=0, z=23.3f, hp').replace('return 23.3f;', 'return z;').replace('std::abs(x-other->x)','std::hypot(x-other->x,y-other->y)')
import subprocess,tempfile
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'test'
    subprocess.run(['c++','-std=c++20','-x','c++','-','-o',exe],input=test[:test.index('int main()')]+'int main(){\n'+'\n'.join(cases)+'\n}',text=True,check=True)
    subprocess.run([exe],check=True)
print('Outside delayed, inside released for each observed tank-held Slag')
