"""Reconstruct actual Protector melee recipients by creature GUID."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

GUARD = 27983
TAUNTS = {31790, 62124}
WINDOW_MS = 8000
EARLY_MS = 3000

def read_rows(path):
    rows = []
    for line in path.read_text().splitlines():
        fields = line.split('\t', 7)
        ms, kind, source, target, spell, entry, value = fields[:7]
        rows.append(dict(index=len(rows), ms=int(ms), kind=kind, source=int(source), target=int(target),
                         spell=int(spell), entry=int(entry), value=int(value), detail=fields[7]))
    assert all(a['ms'] <= b['ms'] for a, b in zip(rows, rows[1:]))
    return rows

def analyze(path, roster):
    roles = {}
    for f in sorted(roster.glob('*.tsv')):
        data = f.read_text()
        guid = int(re.search(r'^guid\t.* Low: (\d+)$', data, re.M)[1])
        roles[guid] = re.search(r'^spec\t(\S+)$', data, re.M)[1]
    assert len(roles) == 5 and len(set(roles.values())) == 5
    tank, = (guid for guid, role in roles.items() if role == 'paladin_prot')
    rows = read_rows(path)
    guards = defaultdict(list)
    tank_actions = defaultdict(list)
    for row in rows:
        if row['entry'] == GUARD:
            guards[row['source']].append(row)
        if row['source'] == tank and row['kind'] in ('spell', 'damage', 'state'):
            tank_actions[row['target']].append(row)

    deaths_by_guard = defaultdict(list)
    for row in rows:
        if row['kind'] == 'death' and row['source'] in roles and row['target'] in guards:
            deaths_by_guard[row['target']].append(row)

    summary = Counter()
    records = []
    for guid, life in sorted(guards.items()):
        melee = [r for r in life if r['kind'] == 'damage' and r['spell'] == 0]
        charge = [r for r in life if r['spell'] == 22120]
        taunts = [r for r in tank_actions[guid] if r['kind'] == 'spell' and r['spell'] in TAUNTS]
        died = next((r for r in life if r['kind'] == 'death' or r['detail'] == 'tribunal_add_death'), None)
        tank_melee = [r for r in tank_actions[guid] if r['kind'] == 'damage' and r['spell'] == 0]
        selects = [r for r in tank_actions[guid] if r['detail'].startswith('tank_state:')]
        summary['guards'] += 1
        summary['guards_with_melee'] += bool(melee)
        summary['guards_without_taunt'] += not taunts
        summary['guards_without_taunt_hitting_nontank'] += not taunts and any(
            r['target'] in roles and r['target'] != tank for r in melee)
        summary['roster_melee_nontank'] += sum(r['target'] in roles and r['target'] != tank for r in melee)
        summary['roster_melee_tank'] += sum(r['target'] == tank for r in melee)
        kills = deaths_by_guard[guid]
        summary['guard_killed_roster'] += len(kills)
        summary['guard_killed_roster_before_any_taunt'] += sum(
            not any(t['index'] < kill['index'] and 'miss=0' in t['detail'] for t in taunts) for kill in kills)
        episodes = []
        for i, taunt in enumerate(taunts):
            end = min(taunts[i+1]['index'] if i+1 < len(taunts) else len(rows),
                      died['index'] if died and died['index'] > taunt['index'] else len(rows))
            def after(r):
                return taunt['index'] < r['index'] < end and r['ms']-taunt['ms'] <= WINDOW_MS
            following = [r for r in melee if after(r)]
            observed_end = rows[end] if end < len(rows) else rows[-1]
            stop_reason = ('time_limit' if observed_end['ms'] - taunt['ms'] > WINDOW_MS else
                           'attempt_end' if end == len(rows) else
                           'guard_death' if observed_end == died else 'next_taunt')
            result = re.search(r'\bmiss=(\d+)', taunt['detail'])
            miss = int(result[1]) if result else None
            before = next((r for r in reversed(melee) if r['index'] < taunt['index']), None)
            first = following[0] if following else None
            first_nontank = next((r for r in following if r['target'] in roles and r['target'] != tank), None)
            first_role = 'none' if not first else roles.get(first['target'], 'non_roster')
            hits_to_guard = [r for r in tank_melee if after(r)]
            selection_samples = [r for r in selects if after(r)]
            summary['taunts'] += 1
            if miss != 0:
                summary['taunt_miss_unknown_or_nonzero'] += 1
            else:
                summary['taunts_miss_zero'] += 1
                bucket = 'tank' if first_role == roles[tank] else 'none' if first_role == 'none' else (
                    'non_roster' if first_role == 'non_roster' else 'nontank')
                summary['first_melee_' + bucket] += 1
                if not first:
                    summary['no_melee_' + stop_reason] += 1
                if first_nontank:
                    elapsed = first_nontank['ms'] - taunt['ms']
                    summary['nontank_within_3s' if elapsed <= EARLY_MS else 'nontank_after_3s'] += 1
                    if first['target'] == tank:
                        summary['tank_then_nontank'] += 1
                    summary['nontank_without_prior_tank_melee'] += not any(
                        r['index'] < first_nontank['index'] for r in hits_to_guard)
            episodes.append(dict(taunt=taunt, miss=miss, previous_guard_melee=before, first_role=first_role,
                                 stop_reason=stop_reason, following_guard_melee=following, charges=[r for r in charge if after(r)],
                                 tank_melee_to_guard=hits_to_guard, tank_selecting_guard=selection_samples,
                                 first_nontank_melee=first_nontank))
        records.append(dict(guard=guid,
                            spawn=next((r for r in life if r['detail'].startswith('tribunal_add_spawn:')), None),
                            first_engage=next((r for r in life if r['detail'].startswith('creature_engage:')), None),
                            death=died, melee=melee, charges=charge, roster_deaths=kills, taunt_windows=episodes))
    return dict(roles=roles, summary=dict(summary), guards=records)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('events', type=Path)
    parser.add_argument('roster', type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze(args.events, args.roster), ensure_ascii=False, indent=2))
