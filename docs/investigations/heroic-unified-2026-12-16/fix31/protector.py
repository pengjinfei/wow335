"""Distinguish charge before pickup from the later splash while a tank closes on a priest."""
from collections import defaultdict
import csv
import gzip
from pathlib import Path
import sys

def opportunities(path, priest):
    """Two or more listed guards in the same check, close to the tank but still outside victim melee."""
    log = path/'TribunalTaunt.txt.gz'
    if not log.is_file():
        return None
    checks, valid, times = set(), False, defaultdict(set)
    with gzip.open(log,'rt') as stream:
        for line in stream:
            if not line.startswith(('tribunal-taunt-candidate ', 'tribunal-rd-prehit ')):
                continue
            parts = line.split()
            v = dict(item.split('=',1) for item in parts[1:] if '=' in item)
            if parts[0]=='tribunal-rd-prehit' and 'effect_pool' in v:
                valid = True
            if v['victim']!=priest:
                continue
            key = v['app_ms'],v['guard']
            if parts[0]=='tribunal-taunt-candidate':
                if (v['listed']=='true' and v['gate']=='outside_melee' and float(v['guard_dist'])<=5
                        and v['guard_los']==v['victim_los']=='true' and v['rd_aura']==v['hor_aura']=='false'):
                    checks.add(key)
            elif (v.get('strict_result')=='255' and v.get('effect_candidate')=='true'
                  and int(v.get('effect_pool','99'))<=3 and v.get('cd_ms')==v.get('gcd_ms')=='0'):
                times[key[0]].add(key[1])
    if not valid:
        return None
    groups = [{g for g in gs if (t,g) in checks} for t,gs in times.items()]
    return set().union(*(gs for gs in groups if len(gs)>=2))


print("batch lane waves charge untouched tauntOtherSinceSpawn double worst1s multiGuards chargedSameId".replace(" ", "\t"))
for table in sys.argv[2:]:
    for row in csv.DictReader(open(table), delimiter='\t'):
        if row['key'] != 'hos':
            continue
        path = Path(sys.argv[1])/row['batch']/row['lane']
        def guid(slot):
            roster = next(path.glob(f'rosters/*slot-{slot}.tsv'))
            return next(s.split()[-1] for s in roster.read_text().splitlines() if s.startswith('guid\t'))
        tank, priest = guid(0), guid(1)
        start, waves, seen, hits, taunts = {}, set(), set(), [], []
        candidates = opportunities(path, priest)
        charged = set()
        charges = untouched = other = 0
        with gzip.open(path/'events.tsv.gz', 'rt') as stream:
            for line in stream:
                ms,kind,src,dst,spell,entry,n,x = line.split('\t',7)
                t = int(ms)
                if entry=='27983' and x.startswith('tribunal_add_spawn:'):
                    start[src] = t
                    if not waves or t-max(waves)>500:
                        waves.add(t)
                if src==tank and kind=='damage' and int(n)>0:
                    seen.add(dst)
                if src==tank and kind=='spell' and spell=='62124':
                    taunts.append((t,dst))
                if src not in start or dst!=priest:
                    continue
                if kind=='spell' and spell=='22120':
                    charges += 1
                    charged.add(src)
                    untouched += src not in seen
                    other += any(start[src]<=u<=t and d!=src for u,d in taunts)
                if kind=='damage' and spell=='42724' and int(n)>0:
                    hits.append((t,int(n)))
        assert len(waves)==int(row['waves'])
        double = sum(t-u <= 1000 for (u,_),(t,_) in zip(hits,hits[1:]))
        worst = max((sum(v for t,v in hits if u<=t<=u+1000) for u,_ in hits), default=0)
        if row['batch']=='hcamp61' and row['lane']=='realm3':
            assert candidates and {"325","326","327"} <= candidates and "325" in charged
            assert double and worst>=14553 and untouched and other
        print(row['batch'],row['lane'],len(waves),charges,untouched,other,double,worst,
              len(candidates) if candidates is not None else "-",
              len(charged & candidates) if candidates is not None else "-",sep='\t')
