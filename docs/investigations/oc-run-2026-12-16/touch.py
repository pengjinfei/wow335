"""Estimate health before Eregos Touch from unit snapshots, intervening hits and receiver_hp."""
import gzip
from pathlib import Path
import re
import sys

for arg in sys.argv[1:]:
    for lane in sorted(Path(arg).glob("realm*")):
        hp, maximum, last, victim, casts = {}, {}, {}, {}, []
        for line in gzip.open(lane/'events.tsv.gz','rb'):
            if not any(tag in line for tag in (b'unit:pos=',b'heal:receiver_hp=',b'\tdamage\t')):
                continue
            t,k,a,b,s,e,v,d=line.split(b'\t',7)
            if d.startswith(b'unit:'):
                if e==b'27656' and b'alive=true combat=true' in d:
                    victim[int(t)]=b
                if e==b'27692' and b' rider=' in d:
                    hp[a],maximum[a]=map(int,re.search(rb'hp=(\d+)/(\d+)',d).groups())
                    last[a]=int(t)
            elif b in hp:
                if d.startswith(b'heal:receiver_hp='):
                    hp[b]=int(re.search(rb'receiver_hp=(\d+)',d)[1])
                elif k==b'damage':
                    if s==b'50341' and a==b and victim and int(t)-max(victim)<=1500:
                        assert maximum[b]*30//100==int(v)
                        casts.append((int(t),int(a),round(hp[b]*100/maximum[b],2),
                              int(victim[max(victim)]==a),int(t)-last[a]))
                    hp[b]-=int(v)
        for row in casts:
            if row[0]<=max(victim):
                print(lane.parent.name,lane.name,*row)
