# 达克萨隆 750 组(127444/127456/127457)：先惊醒谁、当时坦克离怪、之后 5 秒坦克往哪走、8 秒内非坦掉血、是否有人死
import gzip,glob,re,sys,math,collections
from multiprocessing import Pool
W={'127444','127456','127457'}
def one(f):
    tb=None; pos=collections.defaultdict(dict); e=None; dth=[]; dmg=0; first=True
    for l in gzip.open(f,'rt',errors='replace'):
        if first and int(l.split('\t')[0] or 0)>5000:
            first=False
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000; d=c[7]
        if e and t>e[0]+9: break
        if d.startswith('tank_state:'): tb=c[2]
        elif d.startswith('pos:'): pos[c[2]][int(t)]=tuple(map(float,d[4:].split(',')))
        m=re.search(r'creature_engage:victim=(\w+).*?victim_dist=([\d.]+) pos=([-\d.,]+).*?spawn_id=(\d+)',d)
        if m and m[4] in W and not e: e=(t,c[3],float(m[2]),tuple(map(float,m[3].split(','))))
        if e and c[1]=='damage' and len(c[2])<4 and c[3]!=tb and len(c[3])>=4:
            a=re.search(r'amount=(\d+)',d); dmg+=int(a[1]) if a else (int(c[6]) if c[6].isdigit() else 0)
        if e and c[1]=='death': dth.append(c[3])
    if not e: return None
    s=int(e[0]); k=pos[tb].get(s) or pos[tb].get(s-1); k5=pos[tb].get(s+5) or pos[tb].get(s+4)
    return ('/'.join(f.split('/')[-3:-1]),s,'坦' if e[1]==tb else e[1],e[2],round(math.dist(k,e[3]),1) if k else None,'坦5秒移',round(k5[0]-k[0],1) if k and k5 else None,'死' if dth else '')
if __name__=='__main__':
    # 只看有达克萨隆的 realm：request.json 的 plan
    import json
    fs=[]
    for b in sys.argv[1:]:
        for f in glob.glob(b+'/realm*/events.tsv.gz'):
            try: q=open(f.replace('events.tsv.gz','request.json')).read()
            except OSError: continue
            if 'dtk' in q or 'drak' in q.lower(): fs.append(f)
    with Pool(4) as p: R=[x for x in p.imap_unordered(one,fs,1) if x]
    print(len(fs),len(R)); [print(*x) for x in sorted(R,key=lambda x:x[0][5:])]
