"""Rebuild gate decisions and actual spell/death evidence from naturally closed runs."""
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
prior = ROOT.parents[1] / 'hos-shatter-spread-2026-11-05/evidence/analyze.py'
spec = importlib.util.spec_from_file_location('spread_evidence', prior)
spread = importlib.util.module_from_spec(spec)
spec.loader.exec_module(spread)
spread.ROOT = ROOT
pattern = re.compile(r'app_ms=(\d+) bot=(\S+) action=(.*?) boss_found=(true|false) target_entry=(\d+) '
                     r'own_threatened=(\d+) combat=(true|false) engine=(\d+) multiplier=([01])')
phases = ['d0'] if '--d0' in sys.argv else ['d0', 'f1']
reports = []
for phase in phases:
    runs = json.loads((ROOT / f'{phase}-runs.json').read_text())
    assert len(runs) == (1 if phase == 'd0' else 5)
    assert all(r['closed'] for r in runs)
    for run in runs:
        realm = run['realm']
        report = spread.analyze(phase, realm)
        report.update(run=run['run'], attempt=run['attempt'])
        decisions = []
        for line in (ROOT / f'{phase}-realm{realm}-gate.txt').read_text().splitlines():
            match = pattern.search(line)
            assert match, line
            decisions.append(dict(app_ms=int(match[1]), bot=match[2], action=match[3], boss_found=match[4] == 'true',
                                  target_entry=int(match[5]), own_threatened=int(match[6]), combat=match[7] == 'true',
                                  engine=int(match[8]), multiplier=int(match[9])))
        events = [line.split('\t', 7) for line in (ROOT / f'{phase}-realm{realm}-events.tsv').read_text().splitlines()]
        assert all(len(e) == 8 for e in events)
        boss_guids = {e[2] for e in events if e[5] == '27977'}
        assert boss_guids
        contact = min(int(e[0]) for e in events if e[1] == 'damage' and (e[2] in boss_guids or e[3] in boss_guids))
        fire = [e for e in events if e[1] == 'spell' and e[4] == '2894']
        report.update(gate=decisions,
                      boss_first_damage_ms=contact,
                      selected_boss_without_own_match=[d for d in decisions if not d['boss_found'] and d['target_entry'] == 27977],
                      fire_casts=fire,
                      fire_casts_before_boss=[e for e in fire if int(e[0]) < contact],
                      fire_casts_after_boss=[e for e in fire if int(e[0]) >= contact],
                      elemental_events=[e for e in events if e[5] == '15438'],
                      elemental_shatter=[e for e in events if e[1] == 'damage' and e[5] == '15438' and e[4] == '61547'])
        profile = json.loads((ROOT / f'{phase}-realm{realm}-pmon.json').read_text())
        report['gate_pmon'] = [r for m in profile['metrics'] if m['type'] == 'Mult' for r in m['rows'] if r['name'] == 'krystallus']
        assert len(report['gate_pmon']) == 1
        reports.append(report)
        print(phase, realm, run['run'], report['terminal'].split('\t')[3],
              'selected/no-own', len(report['selected_boss_without_own_match']),
              'blocked', sum(d['multiplier'] == 0 for d in report['selected_boss_without_own_match']),
              'fire_casts_pre/boss', len(report['fire_casts_before_boss']), len(report['fire_casts_after_boss']),
              'elemental_shatter', len(report['elemental_shatter']),
              'deaths', [(d['victim'], d['last_damage']['spell'], d['last_damage']['value']) for d in report['deaths']])
(ROOT / ('d0-analysis.json' if phases == ['d0'] else 'analysis.json')).write_text(
    json.dumps(reports, ensure_ascii=False, indent=2) + '\n')
