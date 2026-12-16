"""Pack 196, first 20 seconds from the Shadowcaster's pull."""
import gzip
import math
import sys
from pathlib import Path


def shadow(run):
    tank = caster = None
    mobs = set()
    pos = {}
    contact = None
    lost = melee = bolts = peak = branded = overlap = 0
    expires = {}
    with gzip.open(run / 'events.tsv.gz', 'rt') as log:
        for line in log:
            ms, kind, src, dst, spell, entry, amount, info = line.split('\t', 7)
            if info.startswith('tank_state:'):
                tank = src
            if info.startswith('pos:'):
                pos[src] = tuple(map(float, info[4:].split(',')))
            if info.startswith('creature_engage:'):
                spawn = info.partition('spawn_id=')[2].split(' ')[0]
                if spawn in ('201980', '202107', '202216', '202232'):
                    mobs.add(src)
                if spawn == '201980' and not caster:
                    caster, start = src, int(ms)
                    assert tank in pos and len(pos) >= 5
                    lead = max(p[0] for guid, p in pos.items() if guid != tank) - 577.9
            if not caster:
                continue
            elapsed = int(ms) - start
            if elapsed > 20000:
                break
            if src == caster and info.startswith('unit:pos=') and 'alive=true' in info:
                dist = math.dist(pos[tank], tuple(map(float, info.split()[0][9:].split(','))))
                if dist <= 5 and contact is None:
                    contact = elapsed / 1000
                lost += dst not in ('0', tank)
            if kind == 'damage' and src in mobs and dst in pos and dst != tank:
                melee += spell == '0'
                if spell == '70392':
                    branded += 1
                    expires[dst] = elapsed + 10000
                if src == caster and spell == '70387':
                    bolts += 1
                    overlap += elapsed < expires.get(dst, 0)
                    peak = max(peak, int(amount))
    assert caster, run
    return round(lead, 1), contact, lost, melee, bolts, peak, branded, overlap


if __name__ == '__main__':
    print('run  max_x_past_hold  contact_s  off_tank_samples  melee  bolts  peak  branded  bolts_within_10s')
    for batch in sys.argv[1:]:
        for path in sorted(Path(batch).glob('realm*/events.tsv.gz')):
            print(path.parent, *shadow(path.parent))
