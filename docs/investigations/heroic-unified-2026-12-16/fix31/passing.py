"""Order what follows the first moment a paladin tank could have taken guards running past him (H5-60).

A moment: Righteous Defense ready and castable, >=MIN guards within REACH of the tank, all chasing one teammate
they cannot hit yet. For the next 8 s (its cooldown) list charges at teammates, their damage, and who got it instead.
"""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv, gzip, os, sys
from pathlib import Path

ROOT, MIN, REACH, CD = Path(sys.argv[1]), int(os.environ.get('MIN', 2)), float(os.environ.get('REACH', 5)), 8000

def lane(key):
    path = ROOT/key[0]/key[1]
    if not (path/'TribunalTaunt.txt.gz').is_file():
        return key, None
    guid = lambda f: next(s.split()[-1] for s in f.read_text().splitlines() if s.startswith('guid\t'))
    party = {guid(f): int(f.stem.rsplit('slot-', 1)[1].split('-')[0]) for f in path.glob('rosters/*slot-*.tsv')}
    tank = next(g for g, s in party.items() if s == 0)
    cand, ready, casts = defaultdict(dict), defaultdict(set), []
    with gzip.open(path/'TribunalTaunt.txt.gz', 'rt') as f:
        for line in f:
            if not line.startswith(('tribunal-taunt-c', 'tribunal-rd-prehit ')):
                continue
            v = dict(p.split('=', 1) for p in line.split()[1:] if '=' in p)
            t = int(v['app_ms'])
            if line.startswith('tribunal-taunt-candidate'):
                cand[t][v['guard']] = v
            elif line.startswith('tribunal-taunt-cast'):
                if v['possible'] == 'true':
                    casts.append((t, v['spell'], v['target']))
            elif (v.get('strict_result') == '255' and v.get('effect_candidate') == 'true'
                  and int(v.get('effect_pool', 99)) <= 3 and v.get('cd_ms') == v.get('gcd_ms') == '0'):
                ready[t].add(v['guard'])
    dmg, charge, taunted, rd, first = [], [], [], [], {}
    with gzip.open(path/'events.tsv.gz', 'rt') as f:
        for line in f:
            ms, kind, src, dst, spell, entry, n, x = line.split('\t', 7)
            t = int(ms)
            if src == tank and kind == 'spell' and spell in ('31789', '31790', '62124'):
                (taunted if spell == '31790' else rd).append((t, spell, dst))
            if src == tank and kind == 'damage' and int(n) > 0:
                first.setdefault(dst, t)
            if entry == '27983' and dst in party and dst != tank:
                if kind == 'spell' and spell == '22120':
                    charge.append((t, src))
                if kind == 'damage' and int(n) > 0:
                    dmg.append((t, src, int(n), spell))
    # both clocks tick in ms: the shift shared by the most taunt casts aligns them
    shift = Counter(round((a-e)/20) for a, s, d in casts for e, s2, d2 in rd if s == s2 and d == d2)
    if not shift:
        return key, None
    k = shift.most_common(1)[0][0]
    near = sorted(a-e for a, s, d in casts for e, s2, d2 in rd if s == s2 and d == d2 and abs((a-e)/20-k) <= 2)
    off = near[len(near)//2]
    out, busy = [], -1
    for t in sorted(cand):
        if t < busy:
            continue
        by = defaultdict(set)
        for g in ready[t]:
            v = cand[t].get(g)
            if (v and v['listed'] == 'true' and v['gate'] == 'outside_melee' and float(v['guard_dist']) <= REACH
                    and v['guard_los'] == v['victim_los'] == 'true' and v['rd_aura'] == v['hor_aura'] == 'false'):
                by[v['victim']].add(g)
        victim, gs = max(by.items(), key=lambda i: len(i[1]), default=(None, ()))
        if len(gs) < MIN:
            continue
        e = t-off
        busy = t+CD
        w = lambda rows: [r for r in rows if e <= r[0] <= e+CD]
        ch = [r for r in w(charge) if r[1] in gs]
        real = [r for r in w(rd) if r[1] == '31789']
        got = {r[2] for r in w(taunted)}
        hurt = [r for r in w(dmg) if r[1] in gs]
        out.append(dict(ms=e, slot=party[victim], n=len(gs), charge=len(ch),
                        fresh=sum(first.get(g, 1 << 60) > e for g in gs),
                        rdAt=real[0][0]-e if real else '-', same=len(got & set(gs)), other=len(got-set(gs)),
                        otherAt=min((r[0]-e for r in w(taunted) if r[2] not in gs), default='-'),
                        hit=sum(r[2] for r in hurt), hitOther=sum(r[2] for r in w(dmg) if r[1] not in gs)))
    return key, (len(near), out)

if __name__ == '__main__':
    keys = [(r['batch'], r['lane']) for p in sys.argv[2:] for r in csv.DictReader(open(p), delimiter='\t') if r['key'] == 'hos']
    cols = None
    with ProcessPoolExecutor(6) as pool:
        for key, res in pool.map(lane, keys):
            if res is None:
                print(*key, 'no-align', sep='\t', file=sys.stderr)
                continue
            for r in res[1]:
                if cols is None:
                    cols = list(r)
                    print('batch', 'lane', 'matched', *cols, sep='\t')
                print(*key, res[0], *(r[c] for c in cols), sep='\t')
