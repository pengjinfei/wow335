"""Round 79 counters for finished or running lanes: verify79.py <batch dir>..."""
import gzip,re,sys,glob,collections
from concurrent.futures import ProcessPoolExecutor
def lines(f):
    try:
        with gzip.open(f,'rt',errors='replace') as h: yield from h
    except (OSError,EOFError): return
def one(d):
    c=collections.Counter();held={}
    for l in lines(d+'/Playerbots.txt.gz'):
        if 'walked onto no floor' in l:
            c['停在空处']+=1; m=re.search(r'bot=(\S+).*at \(([-\d.]+),([-\d.]+)\) map=(\d+)',l); held.setdefault((m[1],m[4]),[]).append((m[2],m[3]))
        elif 'paladin-hammer-held' in l: c['锤脚边']+=1
        elif 'gravity bot=' in l and 'falls from z=' in l:
            m=re.search(r'from z=([-\d.]+) (?:to ground|into water at) z=([-\d.]+)',l)
            if m and float(m[1])-float(m[2])>30: c['深坠'+('水' if 'into water' in l else '地')]+=1
    b=[];lust=[];dead=0
    for l in lines(d+'/events.tsv.gz'):
        p=l.split('\t')
        if len(p)<6: continue
        if p[1]=='damage' and '67875' in (p[4],p[5]): b.append(int(p[0])/1000)
        elif p[1]=='spell' and p[4] in ('32182','2825'): lust.append(int(p[0])/1000)
        elif p[1]=='death' and p[2].isdigit() and int(p[2])>=1000: dead+=1
    s=' '.join(f'{k}={v}' for k,v in sorted(c.items()))
    if len(b)>4: s+=f' | 黑骑士三阶段 {b[-1]-b[0]:.0f}s 嗜血距开始 {[round(x-b[0]) for x in lust]}'
    for k,v in held.items(): s+=f' | {k[0]} 图{k[1]} 停 {len(v)} 次 {v[0]}→{v[-1]}'
    return '/'.join(d.split('/')[-2:]),dead,s
if __name__=='__main__':
    ds=[d for a in sys.argv[1:] for d in sorted(glob.glob(a+'/realm*'))]
    with ProcessPoolExecutor(8) as ex:
        for n,dead,s in ex.map(one,ds): print(n,f'死亡{dead}',s)
