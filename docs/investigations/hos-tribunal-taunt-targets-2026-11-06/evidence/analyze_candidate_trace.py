"""Join Tribunal candidate decisions to subsequent Protector melee."""
from bisect import bisect_right
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
from statistics import median
import sys

from analyze_targets import analyze, read_rows

ROOT = Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else 'd1')
EVENTS = ROOT / 'p1-realm7-events.tsv'
MAX_AGE_MS = 1500


def traces(path):
    for line in path.read_text().splitlines():
        m = re.search(r'tribunal-(taunt-candidate|taunt-cast|rd-prehit) (app_ms=.*)$', line)
        if m:
            yield m[1], dict(item.split('=', 1) for item in m[2].split())


def reason(candidate, cast):
    gate = candidate['gate']
    if gate != 'eligible':
        return gate
    if candidate['chosen'] != candidate['victim']:
        return 'other_teammate_chosen'
    if not cast:
        return 'no_trigger_result'
    if cast['possible'] == 'true':
        return 'trigger_can_cast'
    if int(cast['cd_ms']):
        return 'skill_cooldown'
    if int(cast['gcd_ms']):
        return 'global_cooldown'
    return 'cannot_cast_other'


def ready(cast, target, distance, los):
    # CanCastSpell accepts some recoverable failures, including out of range.
    return (cast and cast['possible'] == 'true' and int(cast['target']) == target
            and cast['cd_ms'] == cast['gcd_ms'] == '0' and float(distance) < 30 and los == 'true')


events = read_rows(EVENTS)
offsets = []
for row in events:
    anchor = re.search(r'\bgaze_(?:spawn|tick):ms=(\d+)', row['detail'])
    if anchor:
        offsets.append(int(anchor[1])-row['ms'])
assert offsets, 'no common clock anchors'
offset = round(median(offsets))
assert sum(abs(o-offset) <= 3 for o in offsets) >= .9*len(offsets), offsets

result = analyze(EVENTS, ROOT/'rosters/p1/realm7')
tank, = (guid for guid, role in result['roles'].items() if role == 'paladin_prot')
dead = next((r['ms'] for r in events if r['kind'] == 'death' and r['source'] == tank), None)
taunts = [r for r in events if r['kind'] == 'spell' and r['source'] == tank
          and r['spell'] in (31789, 31790, 62124)]
candidates = defaultdict(list)
prehit = {}
casts = {}
hor = []
hor_by_target = {}
for kind, data in traces(ROOT/'TribunalTaunt.log'):
    if int(data['tank']) != tank:
        continue
    if kind == 'taunt-candidate':
        candidates[int(data['guard'])].append(data)
    elif kind == 'rd-prehit':
        prehit[data['instance'], data['app_ms'], data['guard'], data['victim']] = data
    elif data['spell'] == '31789':
        casts[data['instance'], data['app_ms']] = data
    elif data['spell'] == '62124':
        hor.append(data)
        hor_by_target[data['instance'], data['app_ms'], data['target']] = data
assert candidates and casts, 'diagnostic output was empty'
for records in candidates.values():
    records.sort(key=lambda row: int(row['app_ms']))

overall = Counter()
eligible = Counter()
unlisted_los = Counter()
for records in candidates.values():
    for row in records:
        overall[row['gate']] += 1
        if row['gate'] == 'not_in_attackers':
            unlisted_los[f"guard_{row['guard_los']}_teammate_{row['victim_los']}"] += 1
        if row['gate'] == 'eligible':
            eligible[reason(row, casts.get((row['instance'], row['app_ms'])))] += 1

matched = Counter()
joined = []
ready_before_melee = []
prehit_before_melee = []
early_pickups = []
for guard in result['guards']:
    samples = candidates[guard['guard']]
    timestamps = [int(row['app_ms']) for row in samples]
    for sample in samples:
        if sample.get('early') != 'true' or sample['chosen'] != sample['victim']:
            continue
        sample_ms = int(sample['app_ms'])-offset
        same_tick = [r for r in taunts if abs(r['ms']-sample_ms) <= 3]
        parent = [r for r in same_tick if r['spell'] == 31789 and r['target'] == int(sample['victim'])]
        effects = [r for r in same_tick if r['spell'] == 31790 and r['target'] == guard['guard']]
        first = next((r for r in guard['melee'] if r['ms'] >= sample_ms-3), None)
        early_pickups.append(dict(sample=sample, parent=parent, effects=effects, next_melee=first,
                                  next_melee_role=result['roles'].get(first['target'], 'non_roster') if first else None,
                                  first_melee_of_guard=bool(first and first == guard['melee'][0])))
    for hit in guard['melee']:
        if hit['target'] == tank or hit['target'] not in result['roles']:
            continue
        if dead is not None and hit['ms'] >= dead:
            matched['tank_dead'] += 1
            continue
        hit_app = hit['ms']+offset
        index = bisect_right(timestamps, hit_app)-1
        if index < 0 or hit_app-timestamps[index] > MAX_AGE_MS:
            matched['no_recent_sample'] += 1
            continue
        sample = samples[index]
        if int(sample['victim']) != hit['target']:
            matched['different_victim'] += 1
            continue
        cast = casts.get((sample['instance'],sample['app_ms']))
        classification = reason(sample, cast)
        matched[classification] += 1
        joined.append(dict(guard=guard['guard'], hit=hit, role=result['roles'][hit['target']],
                           sample_age_ms=hit_app-timestamps[index], sample=sample, cast=cast,
                           hand_of_reckoning_at_sample=hor_by_target.get((sample['instance'], sample['app_ms'],
                                                                       str(guard['guard']))),
                           category=classification))

        # Stop at the first observed victim change when looking back through this window.
        for earlier in reversed(samples[:index+1]):
            age = hit_app-int(earlier['app_ms'])
            if age > MAX_AGE_MS or int(earlier['victim']) != hit['target']:
                break
            key = earlier['instance'], earlier['app_ms']
            probe = prehit.get((*key, earlier['guard'], earlier['victim']))
            if probe:
                assert earlier['gate'] == 'outside_melee' or earlier.get('early') == 'true'
                prehit_before_melee.append(dict(
                    hit=hit, role=result['roles'][hit['target']], sample=earlier, probe=probe, sample_age_ms=age,
                    intervening_taunts=[r for r in taunts if r['index'] < hit['index']
                                       and r['ms'] >= hit['ms']-age-3]))
            if earlier['rd_aura'] == 'true' or earlier['hor_aura'] == 'true':
                continue
            # The Hand action samples after the party trigger, within the same update.
            hand = next((hor_by_target[k] for delta in range(4)
                         if (k := (key[0], str(int(key[1])+delta), earlier['guard'])) in hor_by_target), None)
            checks = (
                (casts.get(key), hit['target'], earlier['victim_dist'], earlier['victim_los']),
                (hand, guard['guard'], earlier['guard_dist'], earlier['guard_los']),
            )
            for check, target, distance, los in checks:
                if ready(check, target, distance, los):
                    check_age = hit_app-int(check['app_ms'])
                    if check_age < 0:
                        continue
                    ready_before_melee.append(dict(
                        guard=guard['guard'], hit=hit, sample=earlier, cast=check, check_age_ms=check_age,
                        intervening_taunts=[r for r in taunts if r['index'] < hit['index']
                                           and r['ms'] >= hit['ms']-check_age-3]))

print(json.dumps(dict(clock_offset_ms=offset, clock_anchor_count=len(offsets),
                      clock_max_error_ms=max(abs(o-offset) for o in offsets), max_age_ms=MAX_AGE_MS,
                      guard_summary=result['summary'], candidate_guard_count=sum(bool(rows) for rows in candidates.values()),
                      candidate_gates=overall, eligible_outcomes=eligible, unlisted_los=unlisted_los,
                      righteous_defense_trace_count=len(casts), hand_of_reckoning_trace_count=len(hor),
                      non_tank_melee=matched, tank_death_ms=dead, matched_melee=joined,
                      ready_before_melee=ready_before_melee,
                      hand_of_reckoning=hor,
                      **(dict(early_pickups=early_pickups) if early_pickups else {}),
                      **(dict(prehit_count=len(prehit), prehit_before_melee=prehit_before_melee) if prehit else {})),
                 indent=2))
