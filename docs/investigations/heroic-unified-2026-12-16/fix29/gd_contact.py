"""Gundrak first contact and the side cobra's return path. Usage: gd_contact.py DATA [batch glob ...]"""
import gzip
import json
import re
import sys
from pathlib import Path

PACK = {127019: 377, 127045: 394, 127058: 394, 127013: 418, 127023: 418, 127024: 418,
        127052: 699, 127053: 699, 127057: 699, 127063: 699}


def cobra_return(lane):
    pulled = False
    with gzip.open(lane / 'Playerbots.txt.gz', 'rt', errors='replace') as log:
        for line in log:
            if 'dungeon-run bot=' not in line:
                continue
            if 'pull item=14 along=377 target=Spitting Cobra' in line:
                pulled = True
            if 'pull item=19 along=419' in line or 'along=453 target=' in line:
                break
            if pulled and 'to Spitting Cobra holding' in line and 'los=false' in line:
                return 1
    return 0 if pulled else '-'


def contacts(lane):
    roles = {}
    for roster in lane.glob('rosters/*-slot-*.tsv'):
        fields = dict(line.split('\t', 1) for line in roster.read_text().splitlines() if '\t' in line)
        roles[int(fields['guid'].split()[-1])] = fields['spec']
    tank, = [guid for guid, role in roles.items() if role == 'paladin_prot']
    mage, = [guid for guid, role in roles.items() if role == 'mage_fire']
    groups, first, hits, sheep, deaths = {}, {}, [], [], []
    pos = {}
    with gzip.open(lane / 'events.tsv.gz', 'rt', errors='replace') as events:
        for line in events:
            ms, kind, src, dst, spell, _, value, x = line.rstrip('\n').split('\t', 7)
            t, src, dst = int(ms), int(src), int(dst)
            if x.startswith('route_progress:') and float(x.split('=')[1].split()[0]) > 850:
                break
            if x.startswith('pos:'):
                pos[src] = x[4:].split(',')[:2]
            if x.startswith('creature_engage:'):
                spawn = re.search(r'spawn_id=(\d+)', x)
                pack = PACK.get(int(spawn[1])) if spawn else None
                if pack:
                    groups[src] = pack
                    first.setdefault(pack, (t, dst, pos[tank], pos.get(dst, ['-', '-'])))
            if kind == 'damage' and int(value) > 0:
                hits.append((t, src, dst))
            if kind == 'spell' and spell == '12826' and src == mage:
                sheep.append((t, dst))
            if kind == 'death' and src in roles:
                deaths.append(t)

    lost_sight = cobra_return(lane)
    for pack, (t, victim, tank_pos, victim_pos) in sorted(first.items()):
        def delay(player):
            return next((a-t for a, b, c in hits if a >= t-100 and b == player and groups.get(c) == pack), '-')

        dmg = next((a-t for a, b, c in hits if a >= t and groups.get(b) == pack and c in roles and c != tank), '-')
        poly = any(abs(a-t) < 100 and groups.get(b) == pack for a, b in sheep)
        yield (pack, t/1000, roles.get(victim, 'other'), *tank_pos, *victim_pos, delay(tank), delay(mage),
               int(poly), dmg, sum(t <= a < t+15000 for a in deaths), lost_sight)


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('lane route pack sec target tank_x tank_y victim_x victim_y tank_hit_ms mage_hit_ms sheep non_tank_hit_ms deaths15 lost_sight'.replace(' ', '\t'))
    for pattern in sys.argv[2:] or ['*']:
        for p in sorted(root.glob(pattern + '/realm*/terminal.json')):
            if 'heroic-gd-' not in p.read_text():
                continue
            inputs = json.loads((p.parents[1] / 'inputs.json').read_text())
            route = next(v[:8] for k, v in inputs['sha256'].items() if k.endswith('604-gundrak.route'))
            for row in contacts(p.parent):
                print(p.parent.relative_to(root), route, *row, sep='\t')
