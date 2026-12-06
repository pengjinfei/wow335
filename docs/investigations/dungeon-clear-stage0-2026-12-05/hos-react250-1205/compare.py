"""Treated (realms 1-5, DynamicReactDelay = 0) vs control (realms 6-8): Tribunal wave pickup and non-tank hits, deaths.
Run from the repo root: compare.py <batch dir>[:<treated label>:<control label>]... [--history <baseline batch dir>...]"""
import collections
import gzip
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, 'docs/investigations/dungeon-clear-stage0-2026-12-05')
sys.path.insert(0, 'tools/runlab')
import oracles  # noqa: E402
import tribunal_pickup  # noqa: E402

arms = collections.defaultdict(list)
args = sys.argv[1:]
batches, baseline = (args[:args.index('--history')], args[args.index('--history') + 1:]) if '--history' in args else (args, [])
for spec in batches:  # <batch dir>[:<treated label>:<control label>]
    batch, *labels = spec.split(':')
    treated, control = labels or ('treated (250 ms)', 'control (500 ms)')
    arm_of = {r['realm']: r['arm'] for r in json.loads((Path(batch) / 'runs.json').read_text())}
    for ev in sorted(Path(batch).glob('realm*/events.tsv.gz')):
        arms[treated if arm_of[int(ev.parent.name[5:])] == 'treated' else control].append(ev)
for b in baseline:
    arms['history (HoS 24 batches)'] += sorted(Path(b).glob('realm*/events.tsv.gz'))
print('| arm | runs | kills | waves | pickup median | >=1 s | >=3 s | non-tank creature-s per wave | mage deaths | all deaths |')
print('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
for arm, evs in arms.items():
    d, nt, kills, mage, deaths = [], [], 0, 0, 0
    for ev in evs:
        o = oracles.scan(ev)
        pulls = {p['t']: p for p in o['pulls']}
        for w in tribunal_pickup.waves(ev):
            d.append(w['delay'])
            nt.append(pulls[w['t0']]['nontank_s'])
        kills += oracles.outcome(ev.parent)[0] == 'kill'
        members = oracles.specs(ev.parent)
        mages = {g for g, s in members.items() if s.startswith('mage')}
        for line in gzip.open(ev, 'rt'):
            r = line.split('\t', 3)
            if r[1] == 'death' and r[2] in members:  # death rows: src = the member who died
                deaths += 1
                mage += r[2] in mages
    print(f"| {arm} | {len(evs)} | {kills} | {len(d)} | {statistics.median(d):.0f} ms | "
          f"{100 * sum(x >= 1000 for x in d) / len(d):.0f}% | {100 * sum(x >= 3000 for x in d) / len(d):.0f}% | "
          f"{statistics.mean(nt):.2f} | {mage} | {deaths} |")
