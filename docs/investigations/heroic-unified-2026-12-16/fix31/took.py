import gzip,re,sys
for r in sys.argv[1:]:
    L=[l.rstrip() for l in gzip.open(r+'/Playerbots.txt.gz','rt',errors='replace')]
    ref=None;tk=0
    for n,l in enumerate(L):
        m=re.search(r'bot=(\w+) .*target=(.*?) refused: pack.*tank ([\d.]+)',l)
        if m: ref=(n,m[1],m[2],m[3]);tk=0;continue
        if ref and l.startswith(ref[1]):
            if 'AI Tick' in l: tk+=1
            if tk>15: ref=None;continue
            if 'A:dps assist - OK' in l:
                aft=[]
                for k in L[n:n+2500]:
                    q=re.search(r'target name: (.*?), spellid: (\d+), bot name: '+ref[1],k)
                    if q and q[1]!=ref[1] and 'five' not in q[1]: aft.append(q[1])
                print('/'.join(r.split('/')[-2:]),n,'被拦:',ref[2],'坦离它',ref[3],'隔tick',tk,'-> 之后打',list(dict.fromkeys(aft))[:3]); ref=None
