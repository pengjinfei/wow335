# 冠军的试炼：怪物 68310/68311(法师冠军) 的读条段：每场次数、读完、被打断、期间法系目标；队伍打断技能对法师冠军的使用
import gzip,re,glob,os,collections
from multiprocessing import Pool
K={'1766','57994','2139','15487','31935','72','6552','47528','34490'}
def one(r):
    mage=set();fin=0;st=0;cur={};k=collections.Counter();rt=collections.Counter();rogues=set();interr=0;prev=0
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if t>500: break
        if c[1]=='spell' and c[4] in('68310','68311') and len(c[2])<4: mage.add(c[2]); fin+=1
        if c[1]=='spell' and c[4] in K and len(c[2])==4: k[(c[4],'法师冠军' if c[3] in mage else '别的')]+=1
        if c[1]=='spell' and c[4] in('1752','48638','48666','48665','48668','48657','57993','57970') and len(c[2])==4 : rt['贼打法师' if c[3] in mage else '贼打别的']+=1 if mage else 0
        if c[7].startswith('unit:') and c[2] in mage:
            m=re.search(r'casting=(\d+)',c[7]); v=m[1] if m else '0'
            if v in('68310','68311') and cur.get(c[2])!=v: st+=1
            cur[c[2]]=v
    return r,fin,st,k,rt
if __name__=='__main__':
    rs=[os.path.dirname(q) for q in sorted(glob.glob('*full*/realm*/request.json')) if 'heroic-toc' in open(q).read() and os.path.exists(os.path.dirname(q)+'/events.tsv.gz')]
    with Pool(6) as p: X=[x for x in p.map(one,rs) if x[1]]
    print('有法师冠军的场',len(X),'读完',sum(x[1] for x in X),'每秒采样看到的读条段',sum(x[2] for x in X))
    k=collections.Counter();rt=collections.Counter()
    for x in X:k+=x[3];rt+=x[4]
    print(k,rt,'至少打断过一次的场',sum(any(a[1]=='法师冠军' for a in x[3]) for x in X))
