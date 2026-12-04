import gzip,re,sys,collections
# RD activations inside the Tribunal trace: cd jump to >6000 ms; party-path if previous RD tick had possible=true.
R={1142:'priest',1143:'rogue',1144:'mage',1145:'shaman'}
for d in sys.argv[1:]:
    tot=collections.Counter(); waves=collections.Counter()
    for n in range(1,6):
        try: lines=gzip.open(f'{d}/realm{n}/TribunalTaunt.txt.gz','rt').read().splitlines()
        except FileNotFoundError: continue
        ev=[l.split('\t',7) for l in gzip.open(f'{d}/realm{n}/events.tsv.gz','rt')]
        deaths=[(int(r[0])+13500) for r in ev if r[1]=='death' and int(r[2]) in R]
        prev=None; seen=set(); wv=[]; cast={}
        for l in lines:
            if not l.startswith(('tribunal-taunt-cast','tribunal-taunt-candidate')): continue
            t=int(re.search(r'app_ms=(\d+)',l).group(1))
            if l.startswith('tribunal-taunt-cast') and 'spell=31789' in l:
                cd=int(re.search(r' cd_ms=(\d+)',l).group(1)); hor=int(re.search(r'hor_cd_ms=(\d+)',l).group(1))
                cast[t]=(cd,hor)
                if prev and cd>6000 and prev[0]<1500:
                    tot['party' if prev[1] else 'other']+=1
                prev=(cd,'possible=true' in l)
            elif l.startswith('tribunal-taunt-candidate'):
                g=int(re.search(r'guard=(\d+)',l).group(1))
                if g not in seen:
                    seen.add(g)
                    if not wv or t-wv[-1]>=3000: wv.append(t)
        for t in wv:
            ks=[k for k in cast if k>=t]
            if not ks: continue
            a,b=cast[min(ks)]
            dd=any(t-2000<=x<=t+15000 for x in deaths)
            waves[('rd_ready' if a<=1000 else 'rd_cd', 'death' if dd else 'ok')]+=1
    print(d[:24], dict(tot), dict(waves))
