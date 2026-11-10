"""Align the preparation action, actual positions and first Shatter in the checkpoint."""
from collections import Counter
import csv
import gzip
import json
import math
from pathlib import Path
import re
import sys

scope = Path(sys.argv[1])
run = json.loads((scope/'run.json').read_text())
with gzip.open(scope/'events.tsv.gz', 'rt') as file:
    events = [dict(line=i, rel_ms=int(r[0]), kind=r[1], source=int(r[2]), target=int(r[3]),
                   spell=int(r[4]), entry=int(r[5]), value=int(r[6]), detail=r[7])
              for i, r in enumerate(csv.reader(file, delimiter='\t', quoting=csv.QUOTE_NONE), 1)]
roles = {}
for path in (scope/'rosters').glob('*.tsv'):
    text = path.read_text()
    guid = int(re.search(r'^guid\t.* Low: (\d+)$',text,re.M)[1])
    roles[guid] = re.search(r'^spec\t(\S+)$',text,re.M)[1]
assert len(roles)==5
healer, = (g for g,r in roles.items() if r=='priest_disc')
shaman, = (g for g,r in roles.items() if r=='shaman_elemental')
def first(rows, predicate):
    return next((row for row in rows if predicate(row)),None)

boss = first(events,lambda e:e['entry']==27977 and e['detail'].startswith('creature_engage:'))
trace = (scope/'KrystallusProbe.txt').read_text()
offset = None
if boss:
    anchor = re.search(rf'krystallus-boss-engage app_ms=(\d+) attempt={run["attempt"]} instance=\d+ boss={boss["source"]}\b',trace)
    if anchor:
        offset = int(anchor[1])-boss['rel_ms']
slow = first(events,lambda e:boss and e['rel_ms']>=boss['rel_ms'] and e['source'] in roles
             and e['kind']=='spell' and e['spell']==50833)
stone = first(events,lambda e:slow and e['rel_ms']>=slow['rel_ms'] and e['source'] in roles
              and e['kind']=='spell' and e['spell']==50812)
shatter = first(events,lambda e:slow and e['rel_ms']>=slow['rel_ms'] and e['spell']==61547
                and (e['kind']=='spell' or e['kind']=='damage' and e['target'] in roles))
pulse = [e for e in events if shatter and shatter['rel_ms'] <= e['rel_ms'] <= shatter['rel_ms']+3
         and e['kind']=='damage' and e['spell']==61547 and e['target'] in roles]
positions = [e for e in events if e['source'] in roles and e['detail'].startswith('pos:')]
def point(event):
    return list(map(float,event['detail'][4:].split(',')))

frozen_positions = {}
for guid, role in roles.items():
    sample = first(reversed(positions),lambda e:shatter and e['source']==guid and e['rel_ms']<shatter['rel_ms'])
    if sample:
        frozen_positions[role] = dict(rel_ms=sample['rel_ms'], position=point(sample))

runtime=(scope/'console-window.txt').read_text(errors='replace')
shaman_name = next(iter(re.findall(r'Bot (Khwgjyenfive) logged in',runtime)),None)
actions = []
for n,line in enumerate((scope/'spread.txt').read_text().splitlines(),1):
    fields=dict(re.findall(r'(\w+)=([^ ]+)',line))
    if fields.get('bot')!=shaman_name:
        continue
    fields['trace_line']=n
    fields['rel_ms']=int(fields['app_ms'])-offset if offset is not None else None
    actions.append(fields)
short_steps = []
for i, a in enumerate(actions):
    if a['step']!='1.25' or a['moved']!='true':
        continue
    assert a['slammed']=='false'
    end=tuple(map(float,a['spline_end'].strip('()').split(',')))
    following = actions[i+1] if i+1<len(actions) else None
    if a['rel_ms'] is not None:
        candidates = [e for e in positions if e['source']==shaman and a['rel_ms']<e['rel_ms']<=a['rel_ms']+2000
                      and (not following or e['rel_ms']<=following['rel_ms'])]
        if following and following['rel_ms']<=a['rel_ms']+2000:
            candidates.append(dict(rel_ms=following['rel_ms'], detail='pos:'+following['pos'].strip('()'),
                                   source=shaman, observed_in='next_spread'))
        closest=min(candidates,key=lambda e:math.dist(point(e),end),default=None)
    else:
        closest=None
    short_steps.append(dict(dispatch=a, closest_observation=closest,
                            distance_to_end=math.dist(point(closest),end) if closest else None))
hp = first(reversed(events),lambda e:shatter and e['rel_ms']<shatter['rel_ms'] and e['source']==healer
           and e['detail'].startswith('resource:'))
deaths = [e for e in events if e['kind']=='death' and e['source'] in roles]
healer_damage = sum(e['value'] for e in pulse if e['target']==healer)
by_role = Counter()
for e in pulse:
    by_role[roles[e['target']]] += e['value']
shaman_positions = dict(positions=frozen_positions)
if 'shaman_elemental' in frozen_positions and 'priest_disc' in frozen_positions:
    shaman_positions['healer_shaman_2d']=math.dist(frozen_positions['priest_disc']['position'][:2],
                                                frozen_positions['shaman_elemental']['position'][:2])
print(json.dumps(dict(run=run,roles=roles,clock_offset_ms=offset,boss=boss,slow=slow,stone=stone,shatter=shatter,
                      first_shatter_damage=by_role,healer_last_hp=hp,healer_first_shatter_damage=healer_damage,
                      first_shatter_positions=shaman_positions,shaman_spread_actions=actions,short_steps=short_steps,
                      deaths=deaths),ensure_ascii=False,indent=2))
