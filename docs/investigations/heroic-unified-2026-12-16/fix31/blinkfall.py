"""Every blink (1953) whose destination is more than 10 yd below where the mage stood. Usage: blink.py DATA"""
import gzip,re,sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
def one(f):
    pos={};n=0;out=[]
    try:
        for l in gzip.open(f,'rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8: continue
            if c[1]=='state' and c[7].startswith('pos:'): pos[c[2]]=tuple(map(float,c[7][4:].split(',')[:3]))
            elif c[1]=='spell' and c[4]=='1953' and 'dst=' in c[7]:
                n+=1; d=tuple(map(float,re.search(r'dst=([-\d.,]+)',c[7])[1].split(',')))
                p=pos.get(c[2])
                if p and p[2]-d[2]>10: out.append((f"{f.parent.parent.name}/{f.parent.name}",int(c[0])/1000,p,d))
    except EOFError: pass
    return n,out
if __name__=='__main__':
    fs=list(Path(sys.argv[1]).glob('*/realm*/events.tsv.gz'))
    with ProcessPoolExecutor(8) as ex: r=list(ex.map(one,fs,chunksize=4))
    print(len(fs),'runs',sum(a for a,_ in r),'blinks',sum(len(b) for _,b in r),'falls')
    for _,b in r:
        for x in b: print(*x)
