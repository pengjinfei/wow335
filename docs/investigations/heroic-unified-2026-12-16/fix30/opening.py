"""Measure the openers after Polymorph and the threat before Thunderstorm. One line per event/target."""
import gzip
import json
import math
import re
import sys
from pathlib import Path


def inspect(lane):
    roles = {}
    for f in lane.glob('rosters/*-slot-*.tsv'):
        fields = dict(line.split('\t', 1) for line in f.read_text().splitlines() if '\t' in line)
        roles[fields['spec']] = int(fields['guid'].split()[-1])
    tank, mage, sham = (roles[k] for k in ('paladin_prot', 'mage_fire', 'shaman_elemental'))
    opens, sheep, hits, last, blast = {}, [], [], {}, []
    name = (lane.parent.name+'/'+lane.name, json.loads((lane/'terminal.json').read_text())['scenario'].split('-')[1])
    with gzip.open(lane/'events.tsv.gz', 'rt', errors='replace') as events:
        for line in events:
            t, kind, src, dst, spell, _, value, x = line.split('\t', 7)
            if kind == 'state' and not x.startswith(('creature_engage:', 'unit:pos=')):
                continue
            t, src, dst = map(int, (t, src, dst))
            if x.startswith('creature_engage:'):
                pos = tuple(map(float, x.split(' pos=')[1].split()[0].split(',')))
                opens.setdefault(src, (t, dst, pos))
            if kind == 'spell' and spell == '12826' and src == mage and 'miss=0 ' in x:
                sheep.append((t, dst))
            if kind == 'damage' and int(value) > 0:
                if src in (tank, mage):
                    hits.append((t, src, dst))
                if spell == '59159' and src == sham:
                    prior, victim, threat = last.get(dst, (0, 0, {}))
                    # Absence from the two recorded threat slots does not imply zero threat.
                    headroom = (threat[tank]-threat[sham] if tank in threat and sham in threat else '-')
                    blast.append([t, dst, t-prior, int(victim == tank), headroom, int(value), 0])
            if x.startswith('unit:pos='):
                if blast:
                    for row in reversed(blast):
                        if t-row[0] > 2000:
                            break
                        if row[1] == src and dst == sham:
                            row[-1] = 1
                last[src] = (t, dst, {int(k): int(v) for k, v in re.findall(r' t[12]=(\d+):(\d+)', x)})
    for t, target in sheep:
        if target not in opens or abs(t-opens[target][0]) >= 100:
            continue
        pack = {u for u, (a, _, pos) in opens.items() if t-100 <= a < t+15000 and
                math.dist(pos, opens[target][2]) <= 15 and u != target}
        if not pack:
            continue
        first = min(pack, key=lambda u: opens[u][0])
        def delay(player):
            return next((a-t for a, b, c in hits if a >= t-100 and b == player and c in pack), -1)
        print(*name, 'sheep', t, target, first, opens[first][0]-t, int(opens[first][1] == mage), delay(tank), delay(mage))
    for row in blast:
        print(*name, 'blast', *row)


if __name__ == '__main__':
    root = Path(sys.argv[1])
    for batch in sys.argv[2:]:
        for file in sorted((root/batch).glob('realm*/terminal.json')):
            inspect(file.parent)
