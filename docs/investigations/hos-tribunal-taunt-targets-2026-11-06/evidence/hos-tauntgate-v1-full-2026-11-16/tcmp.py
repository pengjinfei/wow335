"""Tribunal taunt-gate metrics per group: python3 tcmp.py <route> <label>=<dir,dir,...> ..."""
import sys,gzip,glob,collections
sys.path.insert(0,'tools/runlab'); import segments
by_spawn,by_entry,_=segments.load_route(sys.argv[1])
R={'1141':'tank','1142':'priest','1143':'rogue','1144':'mage','1145':'shaman'}
SP={'31789':'RD','62124':'HoR','48827':'AS','48819':'cons','53595':'HotR','61411':'SoR'}
for arg in sys.argv[2:]:
    label,dirs=arg.split('=',1)
    n=wipes=magedead=waves=switch=rdready=0; first=collections.Counter(); within=collections.Counter(); sham6=[]; fsec=0
    for d in dirs.split(','):
        for f in sorted(glob.glob(d+'/realm*/events.tsv.gz')):
            fs=[x for x in segments.fights(f,by_spawn,by_entry) if 'summoned 1665' in x[2]]
            if not fs: continue
            T0,T1,_,dd=fs[0]; n+=1; fsec+=(T1-T0)/1000; wipes+=len(set(dd))>=5
            rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(f,'rt')]
            magedead+=any(r[1]=='death' and r[2]=='1144' and T0<=int(r[0])<=T1+3000 for r in rows)
            prot={r[2] for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')}
            ws=sorted({int(r[0]) for r in rows if r[1]=='state' and r[5]=='27983' and r[7].startswith('tribunal_add_spawn')})
            casts=[(int(r[0]),SP[r[4]]) for r in rows if r[1]=='spell' and r[2]=='1141' and r[4] in SP and r[7].startswith('cast')]
            for w in ws:
                waves+=1; win=[c for t,c in casts if w<=t<=w+6000]
                first[win[0] if win else 'none']+=1
                for c in set(win): within[c]+=1
                sham6.append(sum(int(r[6]) for r in rows if r[1]=='damage' and r[3]=='1145' and r[2] in prot and w<=int(r[0])<=w+6000))
            last={}; lastrd=-1e9
            for r in rows:
                t=int(r[0])
                if r[1]=='spell' and r[2]=='1141' and r[4]=='31789' and r[7].startswith('cast'): lastrd=t
                if r[1]=='damage' and r[2] in prot and r[3] in R:
                    if r[3]=='1144' and last.get(r[2])!='1144': switch+=1; rdready+=t-lastrd>8000
                    last[r[2]]=r[3]
    s=sorted(sham6)
    print(f'## {label}: Tribunal fights {n}, wiped {wipes}, mage died {magedead}, fight s/fight {fsec/max(1,n):.0f}')
    print(f'  waves {waves}; first tank spell in 6 s {dict(first.most_common())}')
    print(f'  share of waves with spell in 6 s', {k:f'{100*v/max(1,waves):.0f}%' for k,v in within.most_common()})
    print(f'  switches onto mage {switch} ({switch/max(1,n):.1f}/fight), RD ready at switch {rdready}')
    if s: print(f'  shaman damage from protectors in first 6 s of a wave: median {s[len(s)//2]} p90 {s[9*len(s)//10]}')
