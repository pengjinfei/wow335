"""Reuse the frozen window audit and add arc requests with subsequent observed bot positions."""
from pathlib import Path
import json
import math
import re

ROOT = Path(__file__).resolve().parent
prior = ROOT.parents[1] / 'hos-spread-window-2026-11-05/evidence/analyze_window.py'
source = prior.read_text()
old = "phases = ['p1'] if '--p1' in sys.argv else ['p2'] if '--p2' in sys.argv else ['p1', 'n1', 'p2', 'n2', 'n3']"
assert source.count(old) == 1
source = source.replace(old, "phases = ['p1'] if '--p1' in sys.argv else ['p1', 'n1']")
exec(compile(source, str(prior), 'exec'), {'__file__': __file__, '__name__': 'window_audit'})
pattern = (r'app_ms=(\d+) bot=(\S+) pos=\(([^)]+)\).*?nearest=([\d.]+).*?'
           r'dest=\(([^)]+)\) moved=(true|false).*?arc=(true|false) boss_pos=\(([^)]+)\)')
reports = []
for path in sorted(ROOT.glob('*-realm*-spread.txt')):
    lines = [line for line in path.read_text().splitlines() if line.strip()]
    rows = []
    for line in lines:
        match = re.search(pattern, line)
        assert match, line
        rows.append(dict(app_ms=int(match[1]), bot=match[2], pos=list(map(float,match[3].split(','))),
                         nearest=float(match[4]), dest=list(map(float,match[5].split(','))),
                         moved=match[6] == 'true', arc=match[7] == 'true',
                         boss_pos=list(map(float,match[8].split(','))), raw=line))
    moves = []
    for i, row in enumerate(rows):
        if not (row['arc'] and row['moved']):
            continue
        assert math.dist(row['pos'][:2],row['dest']) <= 5.03
        assert math.dist(row['dest'],row['boss_pos'][:2]) <= max(35,math.dist(row['pos'][:2],row['boss_pos'][:2])) + .03
        subsequent = [r for r in rows[i+1:] if r['bot'] == row['bot'] and 0 < r['app_ms']-row['app_ms'] <= 2000]
        observed = min(subsequent,key=lambda r:math.dist(r['pos'][:2],row['dest']),default=None)
        moves.append(dict(request=row, subsequent_observation=observed,
                          observed_distance_to_request=math.dist(observed['pos'][:2],row['dest']) if observed else None))
    reports.append(dict(file=path.name, arc_records=sum(r['arc'] for r in rows), accepted_arc_requests=len(moves),
                        subsequent_within1yd=sum(m['observed_distance_to_request'] is not None and
                                                m['observed_distance_to_request'] <= 1 for m in moves),
                        moves=moves))
(ROOT/'arc-observations.json').write_text(json.dumps(reports,indent=2)+'\n')
for r in reports:
    print(r['file'], 'arc records',r['arc_records'],'accepted',r['accepted_arc_requests'],
          'subsequent <=1yd',r['subsequent_within1yd'])
