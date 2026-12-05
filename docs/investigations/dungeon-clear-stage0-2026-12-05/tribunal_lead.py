"""Tribunal waves: creature-seconds on non-tanks (melee proxy) by who hit first, holding the tank's pickup delay fixed.
Run from the repo root: tribunal_lead.py <batch dir>..."""
import collections
import statistics
import sys
from pathlib import Path

sys.path.insert(0, 'tools/runlab')
import oracles, segments  # noqa: E401,E402

_, by_entry, _ = segments.load_route('azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/599-halls-of-stone.route')
cell = collections.defaultdict(list)
for b in sys.argv[1:]:
    for ev in sorted(Path(b).glob('realm*/events.tsv.gz')):
        o = oracles.scan(ev)
        for p in o['pulls']:
            if 'summoned 1665' not in {by_entry.get(o['spawn'].get(e, ('', ''))[1]) for e in p['enemies']} or p['lead'] is None:
                continue
            d = (p['tank_first'] - p['t']) / 1000
            delay = 'tank hits <1 s after contact' if d < 1 else 'tank 1-3 s' if d < 3 else 'tank >=3 s'
            cell[(delay, p['lead'] < 0)].append(p['nontank_s'])
print('| tank pickup | DPS first: waves | non-tank creature-s | tank first: waves | non-tank creature-s |\n|---|---:|---:|---:|---:|')
for delay in ('tank hits <1 s after contact', 'tank 1-3 s', 'tank >=3 s'):
    a, t = cell[(delay, True)], cell[(delay, False)]
    print(f'| {delay} | {len(a)} | {statistics.mean(a):.2f} | {len(t)} | {statistics.mean(t):.2f} |')
