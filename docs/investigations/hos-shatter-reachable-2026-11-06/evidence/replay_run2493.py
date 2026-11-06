"""Align the fatal second pulse and compare the predicted and actual Stoned positions."""
import json
import math
import re
from pathlib import Path

root = Path(__file__).resolve().parent
events = [line.split('\t', 7) for line in (root/'n1-realm1-events.tsv').read_text().splitlines()]
spread = (root/'n1-realm1-spread.txt').read_text().splitlines()
anchors = []
for row in events:
    match = re.search(r'last_move=\(([^)]+)\) issuer=shatter spread age_ms=(\d+)', row[7])
    if row[1] == 'state' and 'fall_detect:' in row[7] and match:
        line, = (l for l in spread if f'spline_end=({match[1]})' in l)
        app = int(re.search(r'app_ms=(\d+)', line)[1])
        anchors.append(dict(offset_ms=app-int(row[0])+int(match[2]), event=row, spread=line))
offset = anchors[0]['offset_ms']
assert len(anchors) == 3 and max(abs(a['offset_ms']-offset) for a in anchors) <= 1

healer, stone, fatal = '1142', 844108, 846113
debuff, = (r for r in events if r[:3] == ['839108', 'spell', healer] and r[4] == '50833')
stoned, = (r for r in events if r[:3] == [str(stone), 'spell', healer] and r[4] == '50812')
pos = next(r for r in events if r[1:3] == ['state', healer] and r[7].startswith('pos:') and int(r[0]) >= stone)
move = max((l for l in spread if 'bnfive ' in l and 'moved=true' in l and
            int(re.search(r'app_ms=(\d+)', l)[1])-offset < stone),
           key=lambda l: int(re.search(r'app_ms=(\d+)', l)[1]))
app, remaining, budget, xyz = re.search(r'app_ms=(\d+).*stone_ms=(\d+) budget=([\d.]+) reachable=\(([^)]+)\)', move).groups()
assert int(app)-offset+int(remaining) == stone
expected = list(map(float, xyz.split(',')))
observed = list(map(float, pos[7][4:].split(',')))
error = math.dist(expected, observed)
assert error < .02
incoming = [r for r in events if r[1]=='damage' and r[3]==healer and int(debuff[0])<=int(r[0])<=fatal]
hits = [r for r in incoming if int(r[0]) == fatal and r[4]=='61547']
total = sum(int(r[6]) for r in hits)
hp = max((r for r in events if r[1:3]==['state', healer] and r[7].startswith('resource:') and int(r[0])<fatal),
         key=lambda r: int(r[0]))
assert total == 9806 and 'hp=9792/' in hp[7]
print(json.dumps(dict(realm=1, run=2493, anchors=anchors, debuff=debuff, stoned=stoned, last_move=move,
                      dispatch_rel_ms=int(app)-offset, predicted=expected, observed=pos, error_3d_yd=error,
                      incoming_damage=incoming, fatal_total=total, last_hp=hp), indent=2))
