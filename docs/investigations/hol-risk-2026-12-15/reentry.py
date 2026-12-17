"""Count pre-entry warnings and 3s bursts. Positions sampled at approx. 1Hz, not action timers."""
import re,gzip,sys,csv,math
from pathlib import Path

def scan(f):
    tank=rogue=None
    unit,blasts,feints,windows={},[],[],[]
    for line in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=line.rstrip('\n').split('\t',7)
        t=int(t)
        if k=='state':
            if x.startswith('tank_state:'):tank=s
            elif x.startswith('resource:') and 'power_type=3 ' in x:rogue=s
            elif x.startswith('creature_engage:') and 'spawn_id=126947' in x:break
            elif x.startswith('unit:pos=') and e=='28585':
                hp,full=map(int,re.search(r'hp=(\d+)/(\d+)',x).groups())
                unit[s]=(t,d,tuple(map(float,x.split()[0][9:].split(',')[:2])),hp/full)
            elif x.startswith('pos:') and s==rogue:
                xy=tuple(map(float,x[4:].split(',')[:2]))
                near=[(who,math.dist(pt,xy),hp) for at,who,pt,hp in unit.values() if t-at<200 and hp>0]
                if (sum(who==tank and hp<=.5 and 10<dist<=15 for who,dist,hp in near)>=2
                    and not any(who==rogue for who,_,_ in near) and not any(0<=t-at<6000 for at in feints)):
                    windows.append(t)
        elif k=='spell' and p=='48659' and s==rogue:feints.append(t)
        elif k=='damage' and p=='22424' and e=='28585' and d==rogue and int(v)>0:blasts.append((t,int(v)))
    peak,at=max([(sum(h for a,h in blasts if t-3000<=a<=t),t) for t,_ in blasts]+[(0,0)])
    soon=sum(any(t<a<=t+2000 for a,_ in blasts) for t in windows)
    return [len(windows),soon,peak,at,sum(0<at-t<=3000 for t in windows)]
if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('batch realm outside soon peak at recent'.split())
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            out.writerow([b.name,f.parent.name,*scan(f)])
