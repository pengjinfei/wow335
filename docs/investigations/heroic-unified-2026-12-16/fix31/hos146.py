# 岩石大厅入口：146 组开打、巡逻巨人(126734/126735)、三人巡逻队(126695/126703/126713)各自何时进战斗、第一下看见谁、坦克当时位置
import gzip,glob,re,sys
from multiprocessing import Pool
G={'126690':'146','126701':'146','126707':'146','126734':'巨A','126735':'巨B','126695':'三','126703':'三','126713':'三'}
def one(f):
    first={}; dead={}; pos={}; tb=None; nm={}
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if t>700: break
        d=c[7]
        if d.startswith('tank_state:'): tb=c[2]
        elif d.startswith('pos:'): pos[c[2]]=d[4:]
        m=re.search(r'creature_engage:victim=(\w+).*?spawn_id=(\d+)',d)
        if m and m[2] in G and G[m[2]] not in first: first[G[m[2]]]=(round(t),'坦' if m[1].endswith('anfive') else m[1][-6:-4],pos.get(tb,'')[:12])
    a=first.get('146',(None,))[0]
    return '/'.join(f.split('/')[-3:-1]),{k:(v[0]-(a or 0),v[1],v[2]) for k,v in first.items()}
if __name__=='__main__':
    fs=[]
    for f in sorted(glob.glob(sys.argv[1])):
        if 'heroic-hos' in open(f.rsplit('/',2)[0]+'/inputs.json').read(200000) or 1: fs.append(f)
    with Pool(4) as p: R=[x for x in p.imap(one,fs,8) if '146' in x[1]]
    print(len(R)); 
    for n,r in R[-40:]: print(n,r)
    print('三人队在146后40秒内进战斗',sum('三' in r and 0<=r['三'][0]<=40 for n,r in R),'巨人',sum(any(k in r and 0<=r[k][0]<=40 for k in('巨A','巨B')) for n,r in R))
