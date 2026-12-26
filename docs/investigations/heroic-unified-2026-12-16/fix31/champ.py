# 冠军的试炼 57 段：坦克被变羊(68311 命中 1xx6 坦克)次数、之后 5 秒内火球命中非坦克次数；非坦克 1.5 秒内承受 火球+拦截 合计占满血；最低血
import gzip,re,glob,os,collections
from multiprocessing import Pool
def one(r):
    mx={};sheep=[];fb=[];ic=[];kick=0
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if t>500: break
        if c[7].startswith('resource:hp='):
            m=re.match(r'resource:hp=(\d+)/(\d+)',c[7]); mx[c[2]]=int(m[2])
        if c[4]=='68311' and c[7].startswith('aura:on') and len(c[2])==4: sheep.append((t,c[2]))
        if c[1]=='damage' and len(c[3])==4 and c[6].isdigit() and int(c[6]):
            if c[4]=='68310': fb.append((t,c[3],int(c[6])))
            if c[4]=='67573': ic.append((t,c[3],int(c[6])))
    return r,mx,sheep,fb,ic
if __name__=='__main__':
    rs=[os.path.dirname(q) for q in sorted(glob.glob('*/realm*/request.json')) if 'heroic-toc' in open(q).read() and os.path.exists(os.path.dirname(q)+'/events.tsv.gz')]
    with Pool(6) as p: X=p.map(one,rs)
    n=0;fbn=0;pair=[];bysheep=0;sh=0
    for r,mx,sheep,fb,ic in X:
        if not(sheep or fb or ic): continue
        n+=1; tank=max(mx,key=mx.get) if mx else ''
        nt=[x for x in fb if x[1]!=tank]; fbn+=len(nt); s=[a for a,g in sheep if g==tank]; sh+=len(s)
        bysheep+=sum(any(0<=x[0]-a<=6 for a in s) for x in nt)
        for t,g,d in ic:
            for u,h,e in fb:
                if g==h and g!=tank and abs(t-u)<=2.5: pair.append((round((d+e)/mx[g],2),r,round(t,1),g,d,e))
    print('有法师/战士冠军的场',n,'坦克被变羊',sh,'非坦克挨火球',fbn,'其中变羊后6秒内',bysheep)
    for x in sorted(pair,reverse=True)[:15]: print(x)
