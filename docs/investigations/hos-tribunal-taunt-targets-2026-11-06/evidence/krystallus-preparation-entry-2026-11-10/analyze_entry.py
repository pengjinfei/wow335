"""Align original-entrance shaman preparation and first Krystallus Shatter."""
from collections import Counter
import csv
import gzip
import json
import math
from pathlib import Path
import re
import sys

scope = Path(sys.argv[1])
run, = json.loads((scope / 'n1-runs.json').read_text())
assert run['realm'] == 1 and run['closed']
prefix = 'n1-realm1'
with gzip.open(scope / f'{prefix}-events.tsv.gz', 'rt') as stream:
    events = [
        dict(line=i, ms=int(row[0]), kind=row[1], source=int(row[2]), target=int(row[3]),
             spell=int(row[4]), entry=int(row[5]), value=int(row[6]), detail=row[7])
        for i, row in enumerate(csv.reader(stream, delimiter='\t', quoting=csv.QUOTE_NONE), 1)
    ]

roles = {}
for path in sorted((scope / 'rosters/n1/realm1').glob('*.tsv')):
    text = path.read_text()
    guid = int(re.search(r'^guid\t.* Low: (\d+)$', text, re.M)[1])
    roles[guid] = re.search(r'^spec\t(\S+)$', text, re.M)[1]
assert len(roles) == 5
healer, = (guid for guid, role in roles.items() if role == 'priest_disc')
shaman, = (guid for guid, role in roles.items() if role == 'shaman_elemental')

def first(rows, predicate):
    return next((row for row in rows if predicate(row)), None)

def spell(row, spell_id):
    return row['kind'] == 'spell' and row['spell'] == spell_id and 'cast:' in row['detail']

def coords(raw):
    return tuple(map(float, raw.strip('()').split(',')))

def fields(line):
    return dict(re.findall(r'(\w+)=([^ ]+)', line))

encounters = {}
for row in events:
    if row['entry'] in {27977, 27975, 27978} and row['detail'].startswith('creature_engage:'):
        encounters.setdefault(row['entry'], row)
    if row['detail'].startswith('tribunal_add_spawn:'):
        encounters.setdefault('tribunal', row)

boss = encounters.get(27977)
offset = None
if boss:
    raw = (scope / f'{prefix}-KrystallusProbe.txt').read_text()
    anchor = re.search(rf'krystallus-boss-engage app_ms=(\d+) attempt={run["attempt"]} instance=\d+ boss={boss["source"]}\b', raw)
    assert anchor
    offset = int(anchor[1]) - boss['ms']

window = [row for row in events if boss and boss['ms'] <= row['ms'] < boss['ms'] + 45000]
slow = first(window, lambda row: row['source'] in roles and spell(row, 50833))
stone = first(window, lambda row: slow and row['ms'] >= slow['ms'] and row['source'] in roles and spell(row, 50812))
shatter = first(window, lambda row: slow and row['ms'] >= slow['ms'] and (
    spell(row, 61547) or row['kind'] == 'damage' and row['spell'] == 61547 and row['target'] in roles))
pulse = [row for row in window if shatter and shatter['ms'] <= row['ms'] <= shatter['ms'] + 3
         and row['kind'] == 'damage' and row['spell'] == 61547 and row['target'] in roles]
positions = [row for row in events if row['source'] in roles and row['detail'].startswith('pos:')]
last_positions = {role: first(reversed(positions), lambda row: shatter and row['ms'] < shatter['ms'] and row['source'] == guid)
                  for guid, role in roles.items()}

actions = []
for index, line in enumerate((scope / f'{prefix}-spread.txt').read_text().splitlines(), 1):
    row = fields(line)
    if row['bot'] == 'Wxiwgdenfive':
        row.update(line=index, ms=int(row['app_ms']) - offset if offset is not None else None)
        actions.append(row)

short_steps = []
for i, row in enumerate(actions):
    if row['step'] != '1.25' or row['moved'] != 'true':
        continue
    assert row['slammed'] == 'false'
    origin, end = coords(row['pos']), coords(row['spline_end'])
    later = actions[i + 1] if i + 1 < len(actions) else None
    observations = []
    if row['ms'] is not None:
        until = min(later['ms'] if later else math.inf, row['ms'] + 2000)
        observations = [dict(ms=p['ms'], pos=coords(p['detail'][4:]), line=p['line'], kind='event')
                        for p in positions if row['ms'] < p['ms'] <= until and p['source'] == shaman]
        if later and later['ms'] <= until:
            observations.append(dict(ms=later['ms'], pos=coords(later['pos']), line=later['line'], kind='next_spread'))
    closest = min(observations, key=lambda p: math.dist(p['pos'], end), default=None)
    initial = math.dist(origin, end)
    error = math.dist(closest['pos'], end) if closest else None
    short_steps.append(dict(dispatch=row, closest=closest, error_3d=error, initial_distance_3d=initial,
                            arrived=error is not None and error <= .15 and initial - error >= .15))

queue = (scope / f'{prefix}-shaman-queue.tsv').read_text().splitlines()
weights = Counter(re.search(r'PUSH:shatter spread - ([\d.]+)', line)[1] for line in queue if 'PUSH:shatter spread - ' in line)
hp = first(reversed(window), lambda row: shatter and row['ms'] < shatter['ms'] and row['source'] == healer
           and row['detail'].startswith('resource:'))
deaths = [row for row in events if row['kind'] == 'death' and row['source'] in roles]
healer_hits = [row for row in pulse if row['target'] == healer]
print(json.dumps(dict(run=run, roles=roles, encounters=encounters, clock_offset_ms=offset, slow=slow, stone=stone,
                      first_shatter=shatter, healer_last_hp=hp, first_shatter_positions=last_positions,
                      healer_first_shatter=sum(row['value'] for row in healer_hits), healer_hits=healer_hits,
                      weights=weights, short_steps=short_steps, actions=actions, deaths=deaths),
                 ensure_ascii=False, indent=2))
