# 队伍脱战时，非坦克队员惊醒没开的怪；治疗有动作记录的直接标 loot，其余看他 4 秒内是否朝远离坦克方向走
import gzip,glob,re,sys,collections,math
from multiprocessing import Pool
def one(f):
    run='/'.join(f.split('/')[-3:-1]); tb=hb=None; tc=False; last=-99; pos=collections.defaultdict(dict); act={}; out=[]; dead={}
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000; d=c[7]
        if d.startswith('tank_state:'):
            tb=c[2]; 
            if 'combat=true' in d: last=t
        elif d.startswith('resource:') and ' mt=1' in d: hb=c[2]
        elif d.startswith('heal_actions:'): act[int(t)]=act.get(int(t),'')+d
        elif d.startswith('pos:'): pos[c[2]][int(t)]=tuple(map(float,d[4:].split(',')))
        elif c[1]=='death' or d.startswith('death'): dead[c[3] if c[3]!='0' else c[2]]=t
        m=re.search(r'creature_engage:victim=(\w+).*?victim_dist=([\d.]+).*?spawn_id=(\d+)',d)
        if m and m[3]!='0' and not m[1].endswith('anfive') and t-last>2.5:
            v=c[3]; s=int(t); p=pos[v].get(s) or pos[v].get(s-1); q=pos[v].get(s-3); k=pos[tb].get(s) if tb else None
            mv=round(math.dist(p,q)) if p and q else None; dt=round(math.dist(p,k)) if p and k else None
            loot=any('loot - OK' in act.get(x,'') for x in range(s-4,s+1)) if v==hb else None
            out.append((run,round(t),m[1][-6:-4],float(m[2]),m[3],'3秒走',mv,'离坦',dt,'拾取' if loot else '',v)); last=t+8
    return out
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/events.tsv.gz')]
    with Pool(4) as p: R=[x for y in p.imap_unordered(one,fs,2) for x in y]
    print(len(fs),'场',len(R),'次；人在走的',sum((x[6] or 0)>6 for x in R)); print(collections.Counter(x[2] for x in R),'治疗拾取',sum(x[9]!='' for x in R))
    for x in sorted(R): 
        if (x[6] or 0)>6: print(*x[:10])
