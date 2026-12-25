# 两个换目标动作来回打架：同一 bot 连续成功的动作里，A/B 交替（A,B,A,B…）达 6 次以上算一段；统计各对动作被浪费的拍数
import gzip,glob,re,sys,collections
from multiprocessing import Pool
PAT=re.compile(r"(\w+five) A:(.*?) - OK")
def one(f):
    H=collections.defaultdict(lambda:[None,None,0]); C=collections.Counter(); T=collections.Counter()
    def close(b):
        a,c,n=H[b]
        if n>=6: C[(b[-6:-4],)+tuple(sorted((a,c)))]+=n
    for l in gzip.open(f,'rt',errors='replace'):
        m=PAT.match(l)
        if not m: continue
        b,x=m[1],m[2]; T[b]+=1; h=H[b]
        # h=[上上次, 上次, 交替次数]
        if x==h[0] and x!=h[1]: h[2]+=1
        else:
            close(b); h[2]=0
        h[0],h[1]=h[1],x
    for b in list(H): close(b)
    return '/'.join(f.split('/')[-3:-1]),C
if __name__=='__main__':
    import json
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/Playerbots.txt.gz')]
    plan={}
    for w in sys.argv[1:]:
        for l in open('/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/docs/investigations/heroic-unified-2026-12-16/fix31/results-round93full.tsv'):
            c=l.split('\t'); plan[c[0]+'/realm'+c[1]]=c[2]
    A=collections.defaultdict(lambda:[0,set(),collections.Counter()])
    with Pool(6) as p:
        for r,c in p.imap_unordered(one,fs):
            for k,n in c.items():
                a=A[k[1:]]; a[0]+=n; a[1].add(r); a[2][plan.get(r,'?')+' '+{'a':'坦','b':'牧','c':'贼','d':'法','e':'萨'}.get(k[0][0],k[0])]+=n
    print(len(fs))
    for k,a in sorted(A.items(),key=lambda x:-x[1][0])[:28]: print(a[0],'拍',len(a[1]),'场',k,a[2].most_common(5))
