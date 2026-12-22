"""Screen simultaneous tank contacts for a switch to the healer before the first tank hit."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys


def inspect(lane, pit=False):
    roles = {}
    for f in lane.glob('rosters/*-slot-*.tsv'):
        row = dict(line.split('\t', 1) for line in f.read_text().splitlines() if '\t' in line)
        roles[row['spec'].split('_')[0]] = row['guid'].split()[-1]
    tank, priest = roles['paladin'], roles['priest']
    packs, targets, attacks = defaultdict(set), defaultdict(list), defaultdict(list)
    heals, damage = [], []
    with gzip.open(lane/'events.tsv.gz', 'rt') as stream:
        for line in stream:
            t, kind, a, b, sid, entry, v, x = line.split('\t', 7)
            t = int(t)
            if x.startswith('creature_engage:') and b == tank:
                if pit and not any(f'spawn_id={n} ' in x for n in (202163, 202165, 202246, 202248)):
                    continue
                packs[t].add(a)
            elif x.startswith('unit:') and b == priest:
                targets[a].append(t)
            elif x.startswith('heal:') and a == priest and b == tank and int(v) > 0:
                heals.append((t, int(v)))
            elif kind == 'damage' and int(v) > 0:
                if a == tank:
                    attacks[b].append(t)
                if b == priest:
                    damage.append((t, a, int(v), sid))
    for t, mobs in sorted(packs.items()):
        if len(mobs) < 2:
            continue
        first = min((u for m in mobs for u in attacks[m] if t <= u < t+5000), default=t+5000)
        stop = min(first, t+3000)
        heal = next(((u, v) for u, v in heals if t <= u < stop), None)
        switched = {m for m in mobs if any(t <= u < stop for u in targets[m])}
        melee = [(m, v) for u, m, v, sid in damage if m in mobs and t <= u < stop and sid == '0']
        yield [t, len(mobs), first-t if first < t+5000 else '-', heal[0]-t if heal else '-',
               heal[1] if heal else '-', len(switched), len(melee), sum(v for m,v in melee)]


if __name__ == '__main__':
    print('batch lane key contactMs mobs firstTankMs healMs amount sawPriest melee damage'.replace(' ', '\t'))
    root = Path(sys.argv[1])
    pit = sys.argv[2:] == ['--pit']
    batches = sorted(p.parent.name for p in root.glob('*/closure.json')) if pit else sys.argv[2:]
    for batch in batches:
        for f in sorted((root/batch).glob('realm*/terminal.json')):
            key = json.loads(f.read_text())['scenario'].split('-')[1]
            if pit and (key != 'pos' or not (f.parent/'events.tsv.gz').exists()):
                continue
            rows = list(inspect(f.parent, pit))
            if batch == 'lfull473' and f.parent.name == 'realm7':
                assert [2526154, 4, 2481, 727, 1241, 4, 4, 19868] in rows
            for row in rows:
                print(batch, f.parent.name, key, *row, sep='\t')
