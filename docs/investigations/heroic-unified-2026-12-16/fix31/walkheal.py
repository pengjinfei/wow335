"""Per run: healer walks "reach party member to heal" that end on the tank, and shaman Healing Wave after a priest death.

walk: an OK walk order started >5 yd from the tank and the healer was within 3 yd of it <=3 s later (H5-57).
near: of those, damage the healer took in the next 4 s. relief: seconds in combat from a priest death until the priest
lives again, the tank dies or combat ends, and the shaman's Healing Wave casts on others in it (H5-58).
"""
from concurrent.futures import ProcessPoolExecutor
import gzip, math, sys
from pathlib import Path

HW = {'49272', '49273'}  # Healing Wave ranks 13, 14

def lane(path):
    role, scenario = {}, (path/'terminal.json').read_text()
    for f in (path/'rosters').glob('*slot-*.tsv'):
        r = dict(l.split('\t', 1) for l in f.read_text().splitlines() if '\t' in l)
        role[r['guid'].split()[-1]] = r['spec'].split('_')[0]
    key = scenario.split('heroic-')[1].split('-')[0] if 'heroic-' in scenario else '?'
    who = {v: k for k, v in role.items()}
    if not {'priest', 'paladin'} <= set(who):
        return None
    priest, tank, shaman = who['priest'], who['paladin'], who.get('shaman')
    pos, orders, hits, dead, windows = {priest: [], tank: []}, [], [], None, []
    fights = False
    with gzip.open(path/'events.tsv.gz', 'rt') as f:
        for line in f:
            p = line.rstrip('\n').split('\t', 7)
            if len(p) < 8:
                continue
            t, kind, src, dst, spell, n, x = int(p[0]), p[1], p[2], p[3], p[4], p[6], p[7]
            if x.startswith('pos:') and src in pos:
                pos[src].append((t, tuple(map(float, x[4:].split(',')[:3]))))
            elif src == priest and x.startswith('heal_actions:') and 'reach party member to heal - OK' in x:
                orders.append(t)
            elif kind == 'damage' and dst == priest and int(n) > 0:
                hits.append((t, int(n)))
            elif kind == 'death' and src == priest:
                dead = [t, 0, 0, 0]
            elif kind == 'death' and src == tank and dead:
                windows.append((*dead, t, 'tank')); dead = None
            elif dead and x.startswith('resource:hp='):
                hp, full = map(int, x.split('=')[1].split()[0].split('/'))
                if src == priest and hp > 0:
                    windows.append((*dead, t, 'reborn')); dead = None
                elif src == shaman and 'in_combat=true alive=true' in x:
                    dead[2] += 1
                elif src == tank and hp*100 <= 65*full and 'in_combat=true' in x:
                    dead[3] += 1
            elif dead and src == shaman and kind == 'spell' and spell in HW and dst != shaman:
                dead[1] += 1
            elif dead and x.startswith('team_stage:out_of_combat'):
                windows.append((*dead, t, 'exit')); dead = None
    tk = dict((t//500, p) for t, p in pos[tank])
    gap = [(t, math.dist(p, tk.get(t//500, tk.get(t//500-1, (9e9, 0, 0))))) for t, p in pos[priest]]
    walks, last = [], -9999
    for o in orders:
        before = [d for t, d in gap if o-1100 <= t <= o]
        after = [(t, d) for t, d in gap if o < t <= o+3000]
        if o-last > 3000 and before and before[-1] > 5 and any(d <= 3 for _, d in after):
            t1 = next(t for t, d in after if d <= 3)
            walks.append((o, round(before[-1], 1), sum(n for t, n in hits if t1 <= t <= t1+4000)))
            last = o
    return path.parent.name, path.name, key, len(orders), walks, windows

if __name__ == '__main__':
    lanes = [p for b in sys.argv[2:] for p in sorted((Path(sys.argv[1])/b).glob('realm*')) if (p/'events.tsv.gz').is_file() and (p/'terminal.json').is_file()]
    print('kind batch lane key a b c d'.replace(' ', '\t'))
    with ProcessPoolExecutor(8) as pool:
        for r in pool.map(lane, lanes, chunksize=4):
            if not r:
                continue
            b, l, k, n, walks, windows = r
            print('run', b, l, k, n, len(walks), '-', '-', sep='\t')
            for w in walks:
                print('walk', b, l, k, *w, '-', sep='\t')
            for start, casts, combat, low, end, why in windows:
                print('relief', b, l, k, f'{start}+{end-start}:{why}', f'shamanCombat={combat}', f'tankLow={low}', f'healingWave={casts}', sep='\t')
