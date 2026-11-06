"""Align realm1 run2491 spread decisions to the recorded first Shatter window."""
import json
import re
from pathlib import Path

prior = Path(__file__).resolve().parents[2] / 'hos-shatter-endpoint-2026-11-06/evidence'
events = [line.split('\t', 7) for line in (prior / 'n1-realm1-events.tsv').read_text().splitlines()]
spread = (prior / 'n1-realm1-spread.txt').read_text().splitlines()
anchors = []
for guid, dest in ((1142, '979.21,794.78,197.16'), (1145, '987.48,801.06,197.31')):
    obs = next(r for r in events if r[1:3] == ['state', str(guid)] and
               r[7].startswith('fall_detect:') and f'last_move=({dest})' in r[7])
    move = next(l for l in spread if f'spline_end=({dest})' in l and 'moved=true' in l)
    age = int(re.search(r'age_ms=(\d+)', obs[7])[1])
    stamp = int(re.search(r'app_ms=(\d+)', move)[1])
    anchors.append(dict(fall_event=obs, dispatch=move, offset=stamp-(int(obs[0])-age)))
offset = anchors[0]['offset']
assert abs(offset-anchors[1]['offset']) <= 2
spell_time = lambda spell: min(int(r[0]) for r in events if r[1]=='spell' and r[4]==str(spell))
debuff = spell_time(50833)
slam = debuff-2000
stone = spell_time(50812)
shatter = spell_time(61547)
roles = {'bnfive': 'healer', 'dnfive': 'mage', 'enfive': 'shaman'}
decisions = {role: [] for role in roles.values()}
for line in spread:
    app = int(re.search(r'app_ms=(\d+)', line)[1])
    suffix = re.search(r'bot=(\S+)', line)[1][-6:]
    rel = app-offset
    if suffix in roles and rel <= stone:
        decisions[roles[suffix]].append(dict(relative_ms=rel, moved='moved=true' in line, log=line))
healer_failed = [r for r in decisions['healer'] if slam < r['relative_ms'] and not r['moved']]
assert len(healer_failed)==9
assert all('range_rejected=6 ground_rejected=6 best=-1.00' in r['log'] for r in healer_failed)
print(json.dumps(dict(run=2491, realm=1, anchors=anchors, estimated_slam_ms=slam, debuff_ms=debuff,
                      stoned_ms=stone, shatter_ms=shatter, decisions=decisions,
                      healer_failed_after_slam=len(healer_failed)), indent=2))
