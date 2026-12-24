# 谁打破了束缚：施放者角色/技能，当时还有几只别的怪在打人，打破前这一下是不是第一下
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
SH={'10955'}
def j(r):
    try: m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read())
    except OSError: return []
    on={};segs=[];dmg=[];cast={}
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8:continue
        t=int(f[0])
        if f[1]=='state' and f[4] in SH:
            if 'aura:on' in f[7]: on.setdefault(f[2],(t,f[3]))
            elif f[2] in on: segs.append((f[2],)+on.pop(f[2])+(t,))
        elif f[1]=='damage' and f[6].isdigit(): dmg.append((t,f[2],f[3],f[4]))
        elif f[1]=='spell' and f[7].startswith('cast:'): cast.setdefault((f[2],f[4]),[]).append(t)
    pl={x[1] for x in dmg if x[3]=='48819'}  # 坦克
    out=[]
    for g,a,pr,b in segs:
        h=[x for x in dmg if x[2]==g and a-1000<=x[0]<=b]
        if not h: continue
        x=h[-1]
        others={y[1] for y in dmg if b-4000<=y[0]<=b+4000 and y[1]!=g and y[2] in {pr}|pl}
        who='牧师' if x[1]==pr else '坦克' if x[1] in pl else '别人'
        pre=''
        if x[3]=='48819':
            c=[c for c in cast.get((x[1],'48819'),[]) if c<=x[0]]
            pre='束缚前已放' if c and c[-1]<a else '束缚后才放'
        out.append((m[1],who,x[3],pre,min(len(others),3),(b-a)//1000,r.split('/')[-3]+'/'+r.split('/')[-2],a,g))
    return out
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(7) as p: o=[y for z in p.map(j,rs) for y in z]
    c=collections.Counter((x[1],x[2],x[3],'还有%d只'%x[4]) for x in o)
    for k,v in c.most_common(26): print(v,k)
    print([x for x in o if x[2]=='5019' and x[4]][:6])
