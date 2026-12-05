"""Tribunal mage deaths: pickup delay and cause of the latest wave that made contact in the 20 s before the death,
against all waves. Run from the repo root: tribunal_mage_deaths.py <batch dir>..."""
import collections
import gzip
import sys
from pathlib import Path

sys.path.insert(0, 'docs/investigations/dungeon-clear-stage0-2026-12-05')
sys.path.insert(0, 'tools/runlab')
import oracles  # noqa: E402
import tribunal_pickup  # noqa: E402

base, died, cause = collections.Counter(), collections.Counter(), collections.Counter()
for b in sys.argv[1:]:
    for ev in sorted(Path(b).glob('realm*/events.tsv.gz')):
        spec = oracles.specs(ev.parent)
        mage = {g for g, s in spec.items() if s.startswith('mage')}
        deaths = [int(r.split('\t', 2)[0]) for r in gzip.open(ev, 'rt') if r.split('\t', 3)[1] == 'death' and r.split('\t', 3)[2] in mage]
        ws = list(tribunal_pickup.waves(ev))
        for w in ws:
            band = 'fast' if w['delay'] < 1000 else 'slow 1-3 s' if w['delay'] < 3000 else 'slow >=3 s'
            base[band] += 1
            w['band'] = band
        for d in deaths:
            near = [w for w in ws if 0 <= d - w['t0'] <= 20000]
            if near:
                died[near[-1]['band']] += 1
                cause[(near[-1]['band'], near[-1]['cause'])] += 1
print('| pickup | all waves | latest wave before a mage death |\n|---|---:|---:|')
for band in ('fast', 'slow 1-3 s', 'slow >=3 s'):
    print(f'| {band} | {base[band]} ({100 * base[band] / sum(base.values()):.0f}%) | {died[band]} ({100 * died[band] / max(1, sum(died.values())):.0f}%) |')
print('\nslow waves before a mage death, by cause:', ', '.join(f'{b} / {c}: {n}' for (b, c), n in cause.most_common() if b != 'fast'))
