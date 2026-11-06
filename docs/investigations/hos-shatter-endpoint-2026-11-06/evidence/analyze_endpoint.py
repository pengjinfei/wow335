"""Audit the actual route submitted to the spline and the encounter outcomes."""
import json
import math
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
prior = root.parents[1] / 'hos-spread-window-2026-11-05/evidence/analyze_window.py'
source = prior.read_text()
old = "phases = ['p1'] if '--p1' in sys.argv else ['p2'] if '--p2' in sys.argv else ['p1', 'n1', 'p2', 'n2', 'n3']"
assert source.count(old) == 1
source = source.replace(old, "phases = ['p1'] if '--p1' in sys.argv else ['p1', 'n1']")
exec(compile(source, str(prior), 'exec'), {'__file__': __file__, '__name__': 'window_audit'})

pattern = re.compile(
    r'app_ms=(\d+) bot=(\S+) pos=\(([^)]+)\).*?dest=\(([^)]+)\) moved=(true|false).*?'
    r'arc=(true|false) boss_pos=\(([^)]+)\) path_rejected=(\d+) request=\(([^)]+)\) '
    r'nav_z=([-\d.]+) spline_end=\(([^)]+)\)')


def point(s):
    return list(map(float, s.split(',')))


reports = []
for file in sorted(root.glob('*-realm*-spread.txt')):
    if '--p1' in sys.argv and not file.name.startswith('p1-'):
        continue
    rows = []
    for line in file.read_text().splitlines():
        if not line.strip():
            continue
        match = pattern.search(line)
        assert match, line
        rows.append(dict(app_ms=int(match[1]), bot=match[2], pos=point(match[3]),
                         end=point(match[4]) + [float(match[10])], moved=match[5] == 'true',
                         arc=match[6] == 'true', boss=point(match[7]), path_rejected=int(match[8]),
                         request=point(match[9]), spline_end=point(match[11])))
    accepted = []
    for i, row in enumerate(rows):
        if not row['moved']:
            continue
        assert math.dist(row['pos'][:2], row['end'][:2]) <= 5.03
        assert math.dist(row['end'][:2], row['boss'][:2]) <= max(35, math.dist(row['pos'][:2], row['boss'][:2])) + .03
        following = [r for r in rows[i+1:] if r['bot'] == row['bot'] and 0 < r['app_ms']-row['app_ms'] <= 2000]
        row['observed_gap_2s'] = min((math.dist(r['pos'][:2], row['end'][:2]) for r in following), default=None)
        row['projection_xy'] = math.dist(row['request'][:2], row['end'][:2])
        row['initial_spline_gap'] = math.dist(row['spline_end'], row['end'])
        accepted.append(row)
    summary = dict(file=file.name, evaluations=len(rows), accepted=len(accepted),
                   accepted_arc=sum(r['arc'] for r in accepted),
                   rejected_paths=sum(r['path_rejected'] for r in rows),
                   projected_over_1yd=sum(r['projection_xy'] > 1 for r in accepted),
                   max_projection_xy=max((r['projection_xy'] for r in accepted), default=None),
                   initial_spline_mismatches=sum(r['initial_spline_gap'] > .02 for r in accepted),
                   observed_within_1yd_2s=sum(r['observed_gap_2s'] is not None and r['observed_gap_2s'] <= 1 for r in accepted))
    reports.append(dict(summary=summary, accepted_moves=accepted))
    print(json.dumps(summary))
(root / 'endpoint-observations.json').write_text(json.dumps(reports, indent=2) + '\n')
