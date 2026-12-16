"""Oculus rider, damage and threat check. One line per drake during Eregos."""
from collections import Counter, defaultdict
import gzip
from pathlib import Path
import re
import sys

def inspect(folder):
    players, drakes = set(), {}
    samples, boss, damage, heals, deaths, shifts = defaultdict(list), [], [], [], [], []
    for line in gzip.open(folder/"events.tsv.gz","rt"):
        t,kind,a,b,s,e,v,d = line.rstrip("\n").split("\t",7)
        t,a,b,s,e,v = map(int,(t,a,b,s,e,v))
        if d.startswith('resource:'):
            players.add(a)
        elif d.startswith("unit:") and e in (27692,27755,27756) and " rider=" in d:
            hp,maximum = map(int,re.search(r"hp=(\d+)/(\d+)",d).groups())
            rider = int(re.search(r" rider=(\d+)",d)[1])
            assert drakes.setdefault(a,(rider,e))==(rider,e)
            samples[a].append((t,hp/maximum*100))
        elif e==27656 and d.startswith("unit:") and 'alive=true combat=true' in d:
            boss.append((t,b))
        elif kind=="damage":
            damage.append((t,a,b,s,v))
        elif d.startswith("heal:"):
            heals.append((t,a,b,v))
        elif kind=="death":
            deaths.append((t,a,b,e))
        elif s==51162 and d.startswith('aura:on'):
            shifts.append(t)
    assert len(players)==5 and not players.intersection(drakes)
    if not boss:
        print(folder, "NO BOSS")
        return
    start,end = boss[0][0],boss[-1][0]
    after = next((t+18000 for t in shifts if t>=start),end)
    def target_at(t):
        return next((u for stamp,u in reversed(boss) if stamp <= t and t - stamp <= 1500), None)
    group = {u for u,values in samples.items() if any(start<=t<=end for t,hp in values)}
    print(folder.parent.name,folder.name,"duration",end-start,"first victim",boss[0][1],"riders",len(group),"deaths",deaths)
    assert len(group)==5 and {drakes[u][0] for u in group} == players
    for u in sorted(group):
        taken = Counter()
        casts, risky = 0,0
        for t,a,b,s,v in damage:
            if not (start<=t<=end and b==u):
                continue
            taken[s]+=v
            if s==50341 and a==u:
                casts += 1
                if target_at(t)==u:
                    risky += 1
        hp=[h for t,h in samples[u] if start<=t<=end]
        early=[h for t,h in samples[u] if after<=t<=after+15000]
        funnel=sum(v for t,a,b,v in heals if start<=t<=end and b==u and a!=u)
        print(u,*drakes[u],round(min(hp),1),round(min(early,default=-1),1),casts,risky,taken[50341],taken[50344],taken[59381],funnel)
for arg in sys.argv[1:]:
    for folder in sorted(Path(arg).glob("realm*")):
        if (folder/"events.tsv.gz").exists():
            inspect(folder)
