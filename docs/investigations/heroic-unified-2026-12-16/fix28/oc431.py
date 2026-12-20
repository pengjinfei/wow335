# usage: oc431.py <data dir>
# Oculus ring pack 431 (spawn 101918 (Centrifuge Construct), 101909, 101898, 101897: who the pack's first engage picks, how far the tank is, deaths in the next 20 s.
import gzip,glob,sys,re,os,collections
D=sys.argv[1]; rows=[]
for f in sorted(glob.glob(D+'/*/realm*/events.tsv.gz')):
    if '-killed' in f: continue
    first=None; tank=None; deaths=[]; hpmin={}
    try:
        for line in gzip.open(f,'rt',errors='replace'):
            p=line.rstrip('\n').split('\t')
            if len(p)<8: continue
            if first is None:
                if 'creature_engage' in p[7] and re.search(r'spawn_id=(101918|101909|101898|101897)\b',p[7]):
                    m=re.search(r'victim=(\S+).*victim_dist=([\d.]+)',p[7]); first=(int(p[0]),p[3],float(m.group(2)))
                continue
            t=int(p[0])
            if t>first[0]+20000: break
            if p[1]=='death' or p[7].startswith('death'): deaths.append((t,p[2],p[3]))
            if p[7].startswith('resource:'):
                m=re.search(r'hp=(\d+)/(\d+)',p[7])
                if m: hpmin[p[2]]=min(hpmin.get(p[2],1.0),int(m.group(1))/int(m.group(2)))
    except Exception as e: continue
    if first: rows.append((f[len(D)+1:-len('/events.tsv.gz')],first,deaths,hpmin))
c=collections.Counter()
for lane,first,deaths,hp in rows:
    members=sorted(hp,key=int)
    tank=members[0] if members else None
    nt=first[1]!=tank
    low=min([v for k,v in hp.items() if k!=tank] or [1])
    c['runs']+=1; c['first on non-tank']+=nt; c['non-tank under 50%']+=low<0.5; c['non-tank at 0']+=low<=0.0
    if nt or low<0.5: print(lane,'t=%.0f'%(first[0]/1000),'victim',first[1],'tank',tank,'dist %.1f'%first[2],'lowest non-tank %.0f%%'%(low*100))
print(dict(c))
