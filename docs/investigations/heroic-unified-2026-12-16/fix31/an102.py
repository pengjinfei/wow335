import sys,gzip,re,glob,math
from concurrent.futures import ProcessPoolExecutor
def job(d):
    try:
        if 'heroic-an' not in open(d+'/request.json').read(): return
        g={}
        for r in glob.glob(d+'/rosters/*slot-*.tsv'):
            kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
        tk=next(k for k,v in g.items() if v=='paladin');P=None;U={};out={}
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000
            if c[1]=='state' and c[2]==tk and c[7].startswith('pos:'): P=tuple(map(float,c[7][4:].split(',')))
            if c[5]=='29340' and c[7].startswith('unit:'):
                m=re.match(r'unit:pos=(\S+)',c[7]);q=tuple(map(float,m[1].split(',')))
                if 'alive=true combat=true' in c[7]:
                    o=out.setdefault(c[2],[t,q,P,None,None,0])
                    if o[3] is None and t>=o[0]+4: o[3]=q;o[4]=P
                    o[5]=t-o[0]
        return d[-22:],{k:v for k,v in out.items() if math.dist(v[1][:2],(536.9,491.4))<8}
    except Exception as e: return d,repr(e)
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e:
        for r in e.map(job,sys.argv[1:]):
            if r and r[1] and not isinstance(r[1],str):
                for k,v in r[1].items(): print(r[0],k,round(v[0]),'mob',tuple(round(x,1) for x in v[1]),'tank',tuple(round(x,1) for x in v[2] or ()),'+4s mob',v[3] and tuple(round(x,1) for x in v[3]),'tank',v[4] and tuple(round(x,1) for x in v[4]),'dur',round(v[5]))
