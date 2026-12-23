import sys,gzip,re,glob,os,math
from concurrent.futures import ProcessPoolExecutor
def scan(d):
    f=d+'/events.tsv.gz'
    guid={}
    for r in sorted(glob.glob(d+'/rosters/*slot-*.tsv')):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l)
        m=re.search(r'Low: (\d+)',kv.get('guid',''))
        if m: guid[m[1]]=kv.get('spec','?')
    out=[];cur=None;pos={};eng='';hp={}
    boss=None
    for l in gzip.open(f,'rt',errors='replace'):
        if '59513' not in l and boss is None and cur is None:
            if '\tpos:' not in l: continue
        c=l.rstrip('\n').split('\t')
        if len(c)<8: continue
        t=int(c[0]);k=c[1]
        if k=='state' and c[2] in guid and c[7].startswith('pos:'):
            pos[c[2]]=tuple(map(float,c[7][4:].split(',')))
        elif k=='state' and c[7].startswith('resource:hp=') and c[2] in guid:
            hp[c[2]]=c[7][12:].split(' ')[0]
        elif k=='spell' and c[4]=='59513':
            if cur: out.append(cur)
            boss=c[2]; v=c[3]
            p=pos.get(v)
            dist={guid[g]:round(math.dist(pos[g],p)) for g in guid if g!=v and g in pos and p}
            cur=dict(t=t,v=v,spec=guid.get(v,'?'),dist=dist,hp0=hp.get(v),dmg=0,by={},drain=0,last=t,n=0,dead=0,first={})
        elif cur:
            if k=='damage' and c[4]=='59513': cur['drain']+=int(float(c[6] or 0));cur['last']=t;cur['n']+=1
            elif k=='damage' and c[3]==boss and t-cur['t']<=20500 :
                a=int(float(c[6] or 0));g=guid.get(c[2],'pet')
                cur.setdefault('ev',[]).append((t,g,a,c[4]))
            elif k=='death' and c[2]==cur['v'] and t-cur['t']<21000: cur['dead']=1
            if t-cur['t']>21000: out.append(cur);cur=None
    if cur: out.append(cur)
    rows=[]
    for c in out:
        end=c['last']+100
        by={}
        for t,g,a,s in c.get('ev',[]):
            if t<=end: by[g]=by.get(g,0)+a
        # first direct swing/cast after embrace by non-dot: ignore known dots
        rows.append('\t'.join(map(str,[os.path.basename(os.path.dirname(d))+'/'+os.path.basename(d),round(c['t']/1000),c['spec'],c['hp0'],c['n'],round((c['last']-c['t'])/1000),c['drain'],sum(by.values()),max(c['dist'].values() or [0]),c['dead'],c['dist'],by])))
    return rows
if __name__=='__main__':
    ds=[l.strip() for l in sys.stdin]
    print('run\tt\tvictim\thp0\tticks\tsecs\tdrain\tdmg\tfar\tdead\tdist\tby')
    with ProcessPoolExecutor(10) as ex:
        for r in ex.map(scan,ds):
            for x in r: print(x)
