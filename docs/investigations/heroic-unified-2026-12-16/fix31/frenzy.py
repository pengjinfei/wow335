import glob,gzip,sys,re,collections
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try:
        if 'heroic-gd-run' not in open(r+'request.json').read(): return None
    except OSError: return None
    T=None;pos={};o=[];dead=None;first=None
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        if '\tpos:' not in l and 'tank_state' not in l and '\t29834\t' not in l: continue
        f=l.rstrip('\n').split('\t');s=f[7];t=int(f[0])/1000
        if s.startswith('tank_state'): T=f[2]
        elif s.startswith('pos:') and s[4]!='=': pos[f[2]]=tuple(map(float,s[4:].split()[0].split(',')))
        elif s.startswith('unit:') and 'combat=true' in s and T in pos:
            p=tuple(map(float,re.search(r'pos=([-\d.,]+)',s)[1].split(',')))
            if 1735<p[0]<1765 and 745<p[1]<790: o.append((t,p,pos[T]))
    if not o: return ('/'.join(r.split('/')[-3:-1]),'无')
    e=o[-1];return ('/'.join(r.split('/')[-3:-1]),round(o[0][0]),round(e[0]-o[0][0]),'怪最低z',min(x[1][2] for x in o),'坦克最低z',min(x[2][2] for x in o),'末 怪',e[1],'坦',e[2])
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=sorted({r for k in('*full8*','*pass8*','*full7*') for r in glob.glob(D+k+'/realm*/') if glob.glob(r+'events.tsv.gz')})
    with ProcessPoolExecutor(8) as p:
        for x in p.map(j,rs):
            if x and x[1]!='无': print(*x)
