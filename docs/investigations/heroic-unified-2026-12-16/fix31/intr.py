# 矿坑冰骸：打断真正停下读条的次数（看怪的 cast_cancel），没停下的算按空，以及按空后 9 秒内的箭。用法 intr.py <批次>...
import glob,gzip,sys,collections
from concurrent.futures import ProcessPoolExecutor
K={'1766':'脚踢','2139':'反制','57994':'风剪'}
def j(r):
    try:
        if 'heroic-pos-run' not in open(r+'request.json').read(): return None
    except OSError: return None
    B=[];I=[];X=[];W=set()
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        t=int(f[0])/1000
        if f[4]=='70277' and f[1] in('damage','spell'): W.add(f[2])
        if f[1]=='damage' and f[4]=='70277': B.append((t,f[2]))
        elif f[7].startswith('cast_cancel'): X.append((t,f[2]))
        elif f[1]=='spell' and f[4] in K: I.append((t,f[3],K[f[4]]))
    o=[]
    for t,g,k in I:
        if g in W: o.append((r.split('/')[-3]+'/'+r.split('/')[-2],round(t,1),k,g,any(abs(t-a)<0.15 and s==g for a,s in X),sum(s==g and 1.3<b-t<9 for b,s in B)))
    return o
if __name__=='__main__':
    rs=sorted({r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')})
    with ProcessPoolExecutor(8) as p: z=[x for q in p.map(j,rs) if q for x in q]
    e=[x for x in z if not x[4]];c=collections.Counter(x[2] for x in z);d=collections.Counter(x[2] for x in e)
    print('打断',len(z),'按空',len(e),{k:(d[k],c[k]) for k in c},'按空后又中箭',sum(x[5] for x in e),'| 真打断后又中箭',sum(x[5] for x in z if x[4]))
    for x in e[-12:]: print(*x)
