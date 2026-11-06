"""Audit frozen action traces and reuse the encounter and endpoint audits."""
import json
import math
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
prior = root.parents[1] / 'hos-shatter-endpoint-2026-11-06/evidence/analyze_endpoint.py'
exec(compile(prior.read_text(), str(prior), 'exec'), {'__file__': __file__, '__name__': 'endpoint_audit'})
endpoint_reports = json.loads((root / 'endpoint-observations.json').read_text())
analysis = json.loads((root / ('p1-analysis.json' if '--p1' in sys.argv else 'closed-analysis.json' if '--closed' in sys.argv else 'analysis.json')).read_text())
pattern = re.compile(r'app_ms=(\d+) bot=(\S+).* best=([\d.-]+).* moved=(true|false).*?'
                     r'speed=([\d.]+).* score_before=([\d.]+).* stone_ms=(-?\d+) budget=([\d.]+) '
                     r'reachable=\(([^)]+)\) step=([\d.]+)$')
reports = []
for report, cohort in zip(endpoint_reports, sorted(analysis, key=lambda r: (r['phase'], r['realm'])), strict=True):
    summary = report['summary']
    phase, realm = cohort['phase'], cohort['realm']
    assert summary['file'] == f'{phase}-realm{realm}-spread.txt'
    metadata = {}
    for line in (root / summary['file']).read_text().splitlines():
        if not line.strip():
            continue
        match = pattern.search(line)
        assert match, line
        metadata[int(match[1]), match[2]] = dict(best=float(match[3]), moved=match[4]=='true', speed=float(match[5]),
                                                before=float(match[6]), window_ms=int(match[7]), budget=float(match[8]),
                                                reachable=list(map(float, match[9].split(','))), step=float(match[10]))
    timed_moves = []
    for move in report['accepted_moves']:
        meta = metadata[move['app_ms'], move['bot']]
        assert meta['moved'] and meta['best'] >= meta['before'] - .02
        assert math.dist(move['pos'][:2], move['end'][:2]) <= meta['step'] + .03
        if meta['window_ms'] < 0:
            assert math.dist(move['end'], meta['reachable']) <= .02
            continue
        chord = math.dist(move['pos'], meta['reachable'])
        assert chord <= meta['budget'] + .03
        assert meta['budget'] <= meta['window_ms'] / 1000 * meta['speed'] + .04
        meta.update(clipped=math.dist(move['end'], meta['reachable']) > .03, scored_chord=chord,
                    current_range=math.dist(move['pos'][:2], move['boss'][:2]),
                    reachable_range=math.dist(meta['reachable'][:2], move['boss'][:2]))
        timed_moves.append(dict(move, **meta))
    clipped = [r for r in timed_moves if r['clipped']]
    # Read the first same-bot probe during Stoned, before a new spread dispatch.
    samples = {}
    runtime = root / f'{phase}-realm{realm}-runtime.txt'
    for match in re.finditer(r'tribunal-ranged-probe app_ms=(\d+) bot=(\S+)[^\n]*?pos=([-0-9.,]+)',
                             runtime.read_text()):
        samples.setdefault(match[2], []).append((int(match[1]), list(map(float, match[3].split(',')))))
    for move in clipped:
        stone_app = move['app_ms'] + move['window_ms']
        for ms, pos in samples.get(move['bot'], []):
            if ms < stone_app:
                continue
            if ms > stone_app + 1800:
                break
            if not any(bot == move['bot'] and move['app_ms'] < at <= ms and meta['moved']
                       for (at, bot), meta in metadata.items()):
                move.update(stoned_probe_ms=ms, stoned_probe=pos,
                            stoned_probe_error_2d=math.dist(pos[:2], move['reachable'][:2]))
            break
    summary.update(timed_evaluations=sum(r['window_ms'] >= 0 for r in metadata.values()),
                   timed_moves=len(timed_moves), clipped_moves=len(clipped),
                   clipped_with_stoned_probe=sum('stoned_probe_ms' in r for r in clipped),
                   clipped_with_stoned_probe_within_1yd=sum(r.get('stoned_probe_error_2d', math.inf) <= 1
                                                           for r in clipped),
                   clipped_outside_range=sum(r['reachable_range'] > max(35, r['current_range']) + .03 for r in clipped),
                   healer_peak=max((b['total_damage'] for b in cohort['healer_shatter_bursts_250ms']), default=0),
                   direct_shatter_deaths=[d['victim'] for d in cohort['deaths']
                                          if d['last_damage'] and d['last_damage']['spell']==61547],
                   terminal=cohort['terminal'], pmon=cohort['pmon'])
    reports.append(dict(summary=summary, timed_moves=timed_moves))
    print(json.dumps(summary, ensure_ascii=False))
(root / ('p1-reachable-observations.json' if '--p1' in sys.argv else 'closed-reachable-observations.json' if '--closed' in sys.argv else 'reachable-observations.json')).write_text(
    json.dumps(reports, indent=2) + '\n')
