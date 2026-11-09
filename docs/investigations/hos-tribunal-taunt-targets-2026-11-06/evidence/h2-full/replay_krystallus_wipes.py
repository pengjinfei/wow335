"""Recompute the first-shatter timelines from the frozen H2 cohort."""
from collections import Counter
import gzip
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIEST, TANK, SHAMAN = 1142, 1141, 1145
CONTROLLER, SHARDLING, FIRE_ELEMENTAL = 27966, 27973, 15438

def events(realm):
    rows = []
    with gzip.open(HERE / f'n1-realm{realm}-events.tsv.gz', 'rt') as stream:
        for line in stream:
            ms, kind, source, target, spell, entry, value, detail = line.rstrip('\n').split('\t', 7)
            rows.append(dict(ms=int(ms), kind=kind, src=int(source), dst=int(target),
                             spell=int(spell), entry=int(entry), value=int(value), detail=detail))
    return rows

def resource(row, guid):
    return row['kind'] == 'state' and row['src'] == guid and row['detail'].startswith('resource:')

def damage_to(row, guid):
    return row['kind'] == 'damage' and row['dst'] == guid

def position(rows, ms, guid):
    row, = (r for r in rows if r['ms'] == ms and r['src'] == guid and r['detail'].startswith('pos:'))
    return tuple(map(float, row['detail'][4:].split(',')))

r2 = events(2)
start, shatter, end = 764253, 772075, 772653
window = [r for r in r2 if start <= r['ms'] <= end]
hits = [r for r in window if damage_to(r, PRIEST)]
before, after = Counter(), Counter()
for r in hits:
    if r['ms'] < shatter:
        before[r['entry']] += r['value']
    elif r['ms'] > shatter:
        after[r['entry']] += r['value']
heal = [r for r in window if r['kind'] == 'state' and r['dst'] == PRIEST and r['detail'].startswith('heal:')]
taunts = [r for r in r2 if start <= r['ms'] <= 773000 and r['kind'] == 'spell'
          and r['src'] == TANK and r['spell'] in {31790, 62124} and r['dst'] in {46, 78, 79, 80}]
assert before == {CONTROLLER: 9215, SHARDLING: 2394}
assert after == {CONTROLLER: 2288, SHARDLING: 209}
assert not heal and [r['ms'] for r in taunts if r['dst'] == 46] == [772873]
distances = {t: math.dist(position(window, t, TANK)[:2], position(window, t, PRIEST)[:2])
             for t in [764253, 770253, 772254]}

r5 = events(5)
summons = [r for r in r5 if r['src'] == SHAMAN and r['kind'] == 'spell' and r['spell'] == 2894]
summon = summons[-1]
boss = next(r for r in r5 if r['entry'] == 27977 and r['detail'].startswith('creature_engage:'))
domination = next(r for r in r5 if r['ms'] == 762490 and r['spell'] == 51503 and r['dst'] == PRIEST)
pack_damage = [r for r in r5 if 764372 <= r['ms'] <= 770375 and damage_to(r, PRIEST)]
pulse = [r for r in r5 if 814541 <= r['ms'] <= 814542 and r['kind'] == 'damage' and r['spell'] == 61547]
pet_hits = [r for r in pulse if r['entry'] == FIRE_ELEMENTAL]
assert {r['src'] for r in pet_hits} == {195}
assert sum(r['value'] for r in pulse if r['dst'] == PRIEST) == 16658
assert sum(r['value'] for r in pack_damage) == 9378
assert sum(r['value'] for r in pack_damage if r['src'] == 195) == 2701
assert boss['ms'] - summon['ms'] == 23067 and pet_hits[0]['ms'] - summon['ms'] == 47748
recalls = [r for r in r5 if summon['ms'] <= r['ms'] <= pet_hits[0]['ms']
           and r['kind'] == 'spell' and r['src'] == SHAMAN and r['spell'] == 36936]
assert not recalls
ooc = next(r for r in r5 if summon['ms'] <= r['ms'] and r['detail'] == 'team_stage:out_of_combat alive=5/5 in_combat=0')
assert boss['ms'] - ooc['ms'] == 8483
summon_pos = tuple(map(float, summon['detail'].split('dst=')[1].split(',')))
recall_distance = math.dist(summon_pos, position(r5, ooc['ms'], SHAMAN))
assert not any(damage_to(r, PRIEST) and boss['ms'] <= r['ms'] < pulse[0]['ms'] for r in r5)
last_hp = max((r for r in r5 if resource(r, PRIEST) and r['ms'] < pulse[0]['ms']), key=lambda r:r['ms'])
assert 'hp=16110/16110' in last_hp['detail']

print(json.dumps(dict(
    realm2=dict(healer_hp=[r for r in window if resource(r, PRIEST)], pre_shatter_add_damage=before,
                post_shatter_add_damage=after, tank_healer_2d_distance=distances, taunts=taunts, incoming=hits,
                adds=[r for r in window if r['dst'] == PRIEST and r['detail'].startswith('creature_engage:')]),
    realm5=dict(domination=domination, summon=summon, boss_engage=boss, pack_damage=pack_damage, recalls=recalls,
                out_of_combat=ooc, distance_to_original_totem_spawn=recall_distance,
                last_healer_hp=last_hp, pulse=pulse, elemental_evades=[r for r in r5 if
                    r['src'] == 195 and r['entry'] == FIRE_ELEMENTAL and r['detail'].startswith('creature_evade:')]
                )), indent=2))
