"""Rebuild old mage death windows; inferred boss coordinates are rounded-log geometry, not ground proof."""
from pathlib import Path
import hashlib
import json
import math
import re

OUT = Path(__file__).resolve().parent
PRIOR = OUT.parents[1] / 'hos-spread-window-2026-11-05/evidence'
reports = []
for realm, start, end in [(1, 860000, 878000), (2, 728000, 745000)]:
    path = PRIOR / f'n3-realm{realm}-events.tsv'
    rows = [line.split('\t', 7) for line in path.read_text().splitlines()]
    assert all(len(row) == 8 for row in rows)
    window = [r for r in rows if start <= int(r[0]) <= end]
    (OUT / f'prior-realm{realm}-window.tsv').write_text('\n'.join('\t'.join(r) for r in window) + '\n')
    spread = PRIOR / f'n3-realm{realm}-spread.txt'
    logs = spread.read_text().splitlines()
    report = dict(realm=realm, source_run=2489 if realm == 1 else 2481,
                  source_events_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  source_spread_sha256=hashlib.sha256(spread.read_bytes()).hexdigest(),
                  mage_states=[r for r in window if r[1] == 'state' and r[2] == '1144' and
                               r[7].startswith(('pos:', 'resource:'))],
                  relevant_spells=[r for r in window if r[1] == 'spell' and r[4] in
                                   ('50833', '50836', '50812', '45438', '59750')],
                  deaths=[r for r in window if r[1] == 'death' and r[2] == '1144'])
    assert len(report['deaths']) == 1
    if realm == 1:
        samples = []
        report['mage_stuck_logs'] = []
        for line in logs:
            match = re.search(r'app_ms=(\d+).*pos=\(([^)]+)\) boss_dist=([\d.]+)', line)
            if match and 882183 <= int(match[1]) <= 887297:
                samples.append((list(map(float, match[2].split(',')))[:2], float(match[3])))
                if 'bot=Wxiwgddnfive ' in line:
                    report['mage_stuck_logs'].append(line)
        assert len(report['mage_stuck_logs']) == 9
        assert all('can_move=true' in line and 'best=-1.00' in line for line in report['mage_stuck_logs'])
        (x0, y0), d0 = samples[0]
        linear = [(2*(x-x0), 2*(y-y0), x*x+y*y-x0*x0-y0*y0-d*d+d0*d0) for (x,y),d in samples[1:]]
        aa, ab, bb, ac, bc = (sum(row[i]*row[j] for row in linear) for i,j in [(0,0),(0,1),(1,1),(0,2),(1,2)])
        det = aa*bb-ab*ab
        assert abs(det) > 1
        boss = ((ac*bb-bc*ab)/det, (bc*aa-ac*ab)/det)
        report['boss_estimate'] = dict(pos=boss, method='least squares of rounded distances, no historical exact snapshot',
                                      rms=math.sqrt(sum((math.dist(boss,p)-d)**2 for p,d in samples)/len(samples)))
        assert report['boss_estimate']['rms'] < .01
        positions = {}
        for row in rows:
            if int(row[0]) > 873304:
                break
            if row[1] == 'state' and row[7].startswith('pos:') and int(row[2]) in range(1141,1146):
                positions[row[2]] = list(map(float,row[7][4:].split(',')))[:2]
        bot = positions['1144']
        peers = [p for guid,p in positions.items() if guid != '1144']
        radius = math.dist(bot,boss)
        current = min(math.dist(bot,p) for p in peers)
        candidates = []
        original = []
        for i in range(12):
            point = (bot[0]+5*math.cos(i*math.pi/6), bot[1]+5*math.sin(i*math.pi/6))
            distance = math.dist(point,boss)
            if distance <= radius:
                if min(math.dist(point,p) for p in peers) > current:
                    original.append(point)
                continue
            point = tuple(boss[k]+(point[k]-boss[k])*(radius-.01)/distance for k in [0,1])
            nearest = min(math.dist(point,p) for p in peers)
            if nearest > current:
                candidates.append(dict(direction=i, pos=point, nearest=nearest,
                                       step=math.dist(point,bot), boss_distance=math.dist(point,boss)))
        assert not original and len(candidates) == 3
        report.update(current_nearest=current, boss_radius=radius, arc_geometry_candidates=candidates,
                      historical_arc_floor_verified=False, peer_positions_sample_ms=873304)
    else:
        report['mage_blocked_logs'] = [line for line in logs if 'bot=Wxiwgddnfive ' in line and
                                      747723 <= int(re.search(r'app_ms=(\d+)',line)[1]) <= 755393]
        assert len(report['mage_blocked_logs']) == 13
        assert all('can_move=false' in line for line in report['mage_blocked_logs'])
        assert any(r[2] == '1144' and r[4] == '45438' for r in report['relevant_spells'])
        assert not any(r[2] == '1144' and r[4] in ('50833','50812') for r in report['relevant_spells'])
    reports.append(report)
(OUT / 'prior-mage-windows.json').write_text(json.dumps(reports,indent=2)+'\n')
print('PASS: both prior death windows, 9 movable-but-stuck records, 13 blocked records, 3 arc geometry candidates')
