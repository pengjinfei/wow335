import gzip,re,sys,collections
# For each protector wave (new 27983 guard guids first seen in taunt-candidate lines), report RD/HoR cooldown at
# first sight and whether a non-tank teammate died within 15 s of arrival (app_ms clock, deaths from T:dead not timed,
# so use guard victim switches: a non-tank victim disappearing from candidates is not death; use events offset instead).
out=[]
for d in sys.argv[1:]:
    for n in range(1,6):
        p=f'{d}/realm{n}/TribunalTaunt.txt.gz'
        try: lines=gzip.open(p,'rt').read().splitlines()
        except FileNotFoundError: continue
        seen=set(); waves=[]; cast={}
        for l in lines:
            if l.startswith('tribunal-taunt-cast') and 'spell=31789' in l:
                t=int(re.search(r'app_ms=(\d+)',l).group(1)); cast[t]=(int(re.search(r' cd_ms=(\d+)',l).group(1)),int(re.search(r'hor_cd_ms=(\d+)',l).group(1)))
            elif l.startswith('tribunal-taunt-candidate'):
                t=int(re.search(r'app_ms=(\d+)',l).group(1)); g=int(re.search(r'guard=(\d+)',l).group(1))
                if g not in seen:
                    seen.add(g)
                    if waves and t-waves[-1][0]<3000: waves[-1][1].append(g)
                    else: waves.append([t,[g]])
        # events: deaths with app offset estimated from first guard damage vs first candidate sighting is fragile; report raw
        for t,gs in waves:
            ks=[k for k in cast if k>=t]
            cd=cast[min(ks)] if ks else None
            out.append((d.split('-')[1]+d.split('-')[2],n,t,len(gs),cd))
for o in out: print(*o)
