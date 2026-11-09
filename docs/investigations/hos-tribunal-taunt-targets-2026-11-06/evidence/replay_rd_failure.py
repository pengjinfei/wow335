"""Join D1's three failed Righteous Defense checks to the preserved DEBUG ticks."""
import hashlib
import json
from pathlib import Path
import re
import struct

from analyze_targets import read_rows

here = Path(__file__).resolve().parent
root = here.parents[3]
data = here / 'd1'
excerpt = [(int(i), line) for i, line in (r.split('\t', 1) for r in
           (data/'rd-failure-window.txt').read_text().splitlines())]
clocks = [(i, int(m[1])) for i, line in excerpt if (m := re.search(r'\bapp_ms=(\d+)', line))]
ticks = [i for i, line in excerpt if line == 'Jxbrvmanfive --- AI Tick ---']
target = '835'
trace = []
for line in (data/'TribunalTaunt.log').read_text().splitlines():
    if 'tribunal-taunt-cast ' not in line:
        continue
    r = dict(item.split('=', 1) for item in line.split('tribunal-taunt-cast ', 1)[1].split())
    if r['spell']=='31789' and r['target']==target and 440300 <= int(r['app_ms']) <= 442000:
        trace.append(r)
assert len(trace) == 4
assert [r['possible'] for r in trace] == ['false', 'false', 'false', 'true']
assert all(r['cd_ms']==r['gcd_ms']=='0' for r in trace)
rows = read_rows(data/'p1-realm7-events.tsv')
smash, = (r for r in rows if r['kind']=='damage' and r['spell']==59865 and r['target']==831
          and r['ms']==428536)
landed = [r for r in rows if r['kind']=='spell' and r['source']==831 and r['spell'] in (31789,31790)
          and r['ms']==430977]
assert {(r['target'],r['spell']) for r in landed} == {(226,31790),(227,31790),(835,31789)}
offset = json.loads((data/'candidate-analysis.json').read_text())['clock_offset_ms']

def dbc(name, id_):
    p = root/'data/world/dbc'/name
    b=p.read_bytes()
    _, count, columns, size, _ = struct.unpack_from('<4s4I', b)
    row, = (r for r in struct.iter_unpack(f'<{columns}i', b[20:20+count*size]) if r[0]==id_)
    return row, hashlib.sha256(b).hexdigest()

spell, spell_hash = dbc('Spell.dbc',59865)
duration, duration_hash = dbc('SpellDuration.dbc',spell[40])
assert spell[95:98] == (0,12,0) and duration[1] == 2000
decoded = []
for r in trace:
    app = int(r['app_ms'])
    # Clock anchors are from adjacent bot logs in the same map.
    starts = [i for i in ticks if max((t for j,t in clocks if j<i), default=-1) <= app <= min((t for j,t in clocks if j>i), default=float("inf"))]
    assert len(starts)==1, (app, starts)
    line = starts[0]
    after = min((i for i in ticks if i>line), default=excerpt[-1][0]+1)
    entries = [(i, t) for i,t in excerpt if line<i<after and '31789' in t]
    if r['possible']=='false':
        assert entries and all('Unit state lost control' in s for _,s in entries)
    else:
        assert any(line<i<after and 'righteous defense on party - OK' in s for i,s in excerpt)
    decoded.append(dict(trace=r,tick_line=line,relative_ms=app-offset,
                        elapsed_after_ground_smash_ms=app-offset-smash['ms'],debug_entries=entries))

early_los, = [(i,t) for i,t in excerpt if 'spellid: 31789' in t and 'result: 47' in t]
assert early_los[0]<decoded[0]['tick_line']
print(json.dumps(dict(run=2488,realm=7,clock_offset_ms=offset,ground_smash=smash,
                      spell_dbc_sha256=spell_hash,spell_duration_dbc_sha256=duration_hash,
                      ground_smash_stun_ms=duration[1],ticks=decoded,
                      separate_earlier_line_of_sight=early_los,taunt_cast_and_hits=landed),indent=2))
