"""Front packs 196/197/200/202/204/182: per-spawn first engage, victim, distance; plus tank state around it."""
import gzip,re,sys
from pathlib import Path
PACK={126715:200,126716:200,126694:202,126711:202,126712:202,126688:204,126689:204,126706:204,
      126743:196,126754:197,126755:197,126756:197,126691:182,126702:182,126708:182}
def run(d):
    rows=[l.rstrip('\n').split('\t',7) for l in gzip.open(d/'events.tsv.gz','rt')]
    seen={}
    for r in rows:
        if r[1]=='state' and r[7].startswith('creature_engage'):
            m=re.search(r'spawn_id=(\d+)',r[7]); s=int(m[1]) if m else 0
            if s in PACK and s not in seen:
                f=dict(re.findall(r'(\w+)=([^\s]+)',r[7]))
                seen[s]=(int(r[0]),PACK[s],f.get('victim'),f.get('victim_dist'),f.get('pos'),f.get('nearest_member'))
    return seen,rows
for d in sys.argv[1:]:
    d=Path(d); term=(d/'terminal.tsv').read_text().split('\t')
    seen,rows=run(d)
    print(f'== {d.parent.name}/{d.name} {term[3]}')
    for s,(t,p,v,vd,pos,nm) in sorted(seen.items(),key=lambda x:x[1][0]):
        print(f'  {t/1000:7.1f}s pack{p} spawn{s} victim={v} dist={vd} pos={pos} nearest={nm}')
