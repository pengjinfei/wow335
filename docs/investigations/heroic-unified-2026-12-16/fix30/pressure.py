"""Read completed heroic runs. Count damage on landing and both upper ambush casters separately."""
import gzip
import json
from pathlib import Path
import sys


def member(lane, slot):
    roster = next((lane / 'rosters').glob(f'*slot-{slot}.tsv'))
    return next(row.split()[-1] for row in roster.read_text().splitlines() if row.startswith('guid\t'))


def inspect(lane, dungeon):
    tank, priest, mage = (member(lane, i) for i in (0, 1, 3))
    constructs, casters, stopped = set(), set(), set()
    gained = pulses = early = bolts = hurt = heals = damage = 0
    out = start = None
    with gzip.open(lane / 'events.tsv.gz', 'rt') as stream:
        for line in stream:
            t, kind, src, dst, spell, entry, value, detail = line.split('\t', 7)
            t = int(t)
            if dungeon == 'oc':
                if entry == '27641' and detail.startswith('unit:pos='):
                    constructs.add(src)
                if src == tank and detail.startswith('resource:'):
                    out = t if 'in_combat=false' in detail else None
                if src != mage:
                    continue
                gained += spell == '59276' and detail.startswith('aura:on')
                pulses += spell == '59277' and kind == 'spell'
                if kind == 'damage' and spell == '59277' and dst in constructs and int(value) > 0:
                    early += out is not None and t-out <= 1250
            elif dungeon == 'pos':
                if entry in ('36841', '36842') and detail.startswith('creature_engage:') and 'spawn_id=0 ' in detail:
                    if float(detail.split('pos=')[1].split(',')[1]) < -30:
                        if start is None:
                            start = t
                        if entry == '36842':
                            casters.add(src)
                if start is None or t > start+25000:
                    continue
                if kind == 'spell' and dst in casters and spell in ('1766', '2139', '57994', '72', '6552', '47528'):
                    stopped.add(dst)
                if kind == 'damage' and src in casters and spell == '70277':
                    bolts += 1
                    hurt += dst != tank
                    heals += dst == priest
                    damage += int(value)
    removed = waiting = 0
    with gzip.open(lane / 'Playerbots.txt.gz', 'rt', errors='replace') as stream:
        for line in stream:
            removed += line.startswith('end combat pulse ') and 'aura=59276 removed=true' in line
            waiting += line.startswith('self resurrect waiting ')
    if lane.parent.name == 'lfull542' and lane.name == 'realm6':
        assert (gained, early) == (4, 2)
    if lane.parent.name == 'hfull543' and lane.name == 'realm3':
        assert (len(casters), len(stopped), heals) == (2, 1, 4)
    return gained, removed, pulses, early, len(casters), len(stopped), bolts, hurt, heals, damage, waiting


if __name__ == '__main__':
    print('batch lane dungeon gained removed pulses early casters interrupted bolts nonTank priest damage waits'.replace(' ', '\t'))
    for batch in sys.argv[2:]:
        root = Path(sys.argv[1])/batch
        assert (root/'closure.json').exists()
        for path in sorted(root.glob('realm*/terminal.json')):
            record = json.loads(path.read_text())
            key = record['scenario'].split('-')[1]
            if key in ('pos', 'oc') or int(record['terminal_row'].split('\t')[5]):
                print(batch, path.parent.name, key, *inspect(path.parent, key), sep='\t')
