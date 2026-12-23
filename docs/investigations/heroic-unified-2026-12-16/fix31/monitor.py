"""Compare Urom recovery, Shatter, Tribunal pickup and Colossus positioning by lane."""
from collections import Counter, defaultdict
import gzip
import json
import math
from pathlib import Path
import sys


def inspect(lane, key):
    out = Counter()
    members, tank = set(), None
    positions, targets, adds = {}, {}, {}
    waves, first, incoming = {}, {}, defaultdict(list)
    stones, blasts, damage = {}, defaultdict(set), Counter()
    patch, end = False, None
    elemental = {}
    patrol = False
    with gzip.open(lane/'events.tsv.gz', 'rt') as stream:
        for line in stream:
            ms, kind, src, dst, spell, entry, amount, info = line.split('\t', 7)
            t, n = int(ms), int(amount)
            if info.startswith('tank_state:'):
                tank = src
                if key == 'hos':
                    targets[t] = (dst, info.split('entry=')[1].split()[0])
            if info.startswith('pos:'):
                members.add(src)
                if src == tank and key == 'hos':
                    positions[t] = tuple(map(float, info[4:].split(',')[:2]))
            if key == 'oc':
                if kind == 'damage' and spell == '51103':
                    patch = True
                    if end is not None and dst in members:
                        out['ice'] += n
                        out['lastMs'] = t-end
                if patch and end is None and info.startswith('team_stage:out_of_combat'):
                    end = t
                    out['observed'] = 1
                if end is not None and kind == 'damage' and spell == '51132' and src == dst:
                    out['bombs'] += 1
                    out['self'] += n
            elif key == 'gd':
                if not patrol and info.startswith('creature_engage:') and 'spawn_id=127069 ' in info:
                    patrol = True
                    out['patrol'] = 1
                    out['past'] = float(info.split('pos=')[1].split(',')[1]) > 830
                    out['other'] = dst != tank
                if entry == '29573' and info.startswith('unit:pos='):
                    elemental[src] = tuple(map(float, info.split()[0][9:].split(',')))
                if entry == '29573' and kind == 'spell' and spell == '54801' and src in elemental:
                    x, y, z = elemental[src]
                    out['charges'] += 1
                    out['south'] += y < 710
                    out['originY'] = min(out.get('originY', 9999), y)
            elif key == 'hos':
                if kind == 'spell' and spell == '50812' and src in members:
                    stones[src] = t
                if kind == 'spell' and spell == '61547' and src in members:
                    if t-stones.get(src, -10000) > 4000:
                        blasts[t].add(src)
                    else:
                        blasts[t]
                if kind == 'damage' and spell == '61547' and dst in members:
                    damage[t, dst] += n
                    out['shatter'] += n
                if info.startswith('tribunal_add_spawn:') and entry == '27983':
                    if not waves or t-max(waves) > 500:
                        waves[t] = set()
                    waves[max(waves)].add(src)
                if entry in ('27983', '27984') and info.startswith('unit:pos=') and 'alive=true' in info:
                    adds[src, t] = tuple(map(float, info.split()[0][9:].split(',')[:2]))
                if kind == 'damage' and n > 0:
                    if src == tank:
                        first.setdefault(dst, t)
                    if dst in members and dst != tank:
                        if entry == '27983':
                            incoming[src].append((t, n))
                        elif entry == '27984':
                            out['caster'] += n
    if key == 'hos':
        out['blasts'] = len(blasts)
        out['mobile'] = sum(map(len, blasts.values()))
        out['maxHit'] = max(damage.values(), default=0)
        for start, ids in waves.items():
            out['waves'] += 1
            locked = 0
            for t, p in positions.items():
                if not start <= t < start+10000:
                    continue
                near = [math.dist(p, adds[i, t]) for i in ids if (i, t) in adds and first.get(i, math.inf) > t]
                if len(near) < 2 or min(near) > 12:
                    continue
                u, e = targets[min(targets, key=lambda z: abs(z-t))]
                if e == '27984' and (u, t) in adds and 20 < math.dist((915, 355), adds[u, t]) <= 35:
                    locked += 1
            hits = [(i, t, n) for i in ids for t, n in incoming[i] if start <= t < start+15000]
            out['locked'] += locked >= 2
            out['before'] += any(t < first.get(i, math.inf) for i, t, _ in hits)
            out['heavy'] += sum(n for _, _, n in hits) >= 10000
    if key == 'oc':
        with gzip.open(lane/'Playerbots.txt.gz') as log:
            for line in log:
                if b'made action leave frostbomb useless' in line:
                    out['blocked'] += 1
                if b'mage-lord urom made action renew on party useless' in line:
                    out['renew'] += 1
    return out


if __name__ == '__main__':
    cols = 'observed ice lastMs bombs self blocked renew blasts mobile shatter maxHit waves locked before heavy caster charges south originY patrol past other'.split()
    print('batch', 'lane', 'key', *cols, sep='\t')
    for batch in sys.argv[2:]:
        root = Path(sys.argv[1])/batch
        assert (root/'closure.json').exists(), batch
        for p in sorted(root.glob('realm*/terminal.json')):
            key = json.loads(p.read_text())['scenario'].split('-')[1]
            if key not in ('gd', 'oc', 'hos'):
                continue
            c = inspect(p.parent, key)
            if batch == 'hfull583' and p.parent.name == 'realm8':
                assert c['self'] == 11372 and c['renew'] and c['blocked'], c
            if batch == 'lfull581' and p.parent.name == 'realm5':
                assert c['locked'] and c['heavy'], c
            if batch == 'hfull581' and p.parent.name == 'realm8':
                assert c['mobile'] and c['maxHit'] >= 16998, c
            if batch == 'lring57' and p.parent.name == 'realm8':
                assert c['south'], c
            print(batch, p.parent.name, key, *(int(c[k]) if isinstance(c[k], bool) else c[k] for k in cols), sep='\t')
