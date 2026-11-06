"""Add short-step and first-Slam metrics to the endpoint audit."""
import json
import math
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
prior = root.parents[1] / 'hos-shatter-endpoint-2026-11-06/evidence/analyze_endpoint.py'
exec(compile(prior.read_text(), str(prior), 'exec'), {'__file__': __file__, '__name__': 'endpoint_audit'})
endpoints = json.loads((root / 'endpoint-observations.json').read_text())
analysis = json.loads((root / ('p1-analysis.json' if '--p1' in sys.argv else 'analysis.json')).read_text())
out = []
for report, cohort in zip(endpoints, sorted(analysis, key=lambda r: (r['phase'], r['realm'])), strict=True):
    summary = report['summary']
    assert summary['file'] == f"{cohort['phase']}-realm{cohort['realm']}-spread.txt"
    metadata = {}
    for line in (root / summary['file']).read_text().splitlines():
        m = re.search(r'app_ms=(\d+) bot=(\S+).* moved=true slammed=(true|false).* step=([\d.]+)$', line)
        if m:
            metadata[int(m[1]), m[2]] = (m[3] == 'true', float(m[4]))
    short = []
    for move in report['accepted_moves']:
        slammed, step = metadata[move['app_ms'], move['bot']]
        assert step in (2.5, 5)
        assert math.dist(move['pos'][:2], move['end'][:2]) <= step+.03
        if step == 2.5:
            short.append(dict(move, slammed=slammed))
    h = cohort['ground_slam_snapshots']
    summary.update(short_accepted=len(short), short_preparation=sum(not m['slammed'] for m in short),
                   short_within_1yd_2s=sum(m['observed_gap_2s'] is not None and m['observed_gap_2s'] <= 1 for m in short),
                   first_slam_healer_spacing=h[0]['healer_nearest_center2d'] if h else None,
                   healer_peak_burst=max((b['total_damage'] for b in cohort['healer_shatter_bursts_250ms']), default=0))
    out.append(dict(summary=summary, short_moves=short))
    print(json.dumps(summary))
(root / 'short-step-observations.json').write_text(json.dumps(out, indent=2)+'\n')
