# 坦克活着却站着不动（每秒 <1 码），没有怪以它为目标，6.5 码内也没有战斗中的怪，而有怪一直盯着别的队员 >= 8 秒。
# 参数=批次目录。列：秒数 副本 场 起 | 坦克到最近那只怪起->止 | 怪移动过没有 | 队员挨打量 | 怪
import collections, glob, gzip, math, re, sys
from concurrent.futures import ProcessPoolExecutor


def job(r):
    sc = re.search(r'heroic-(\w+?)5?-run', open(r + '/request.json').read())[1]
    team = {}
    for f in glob.glob(r + '/rosters/*slot-*.tsv'):
        kv = dict(l.rstrip('\n').split('\t', 1) for l in open(f) if '\t' in l)
        team[re.search(r'Low: (\d+)', kv['guid'])[1]] = kv['spec']
    tank = next(g for g, s in team.items() if s.endswith('prot'))
    P, U, hp, out, cur, last, q0 = {}, {}, {}, [], [], None, None
    dmg = collections.Counter()
    for l in gzip.open(r + '/events.tsv.gz', 'rt', errors='replace'):
        c = l.rstrip('\n').split('\t')
        if len(c) < 8 or not c[0].isdigit():
            continue
        s = int(c[0]) // 1000
        if s != last and last is not None and tank in P:
            q = P[tank]
            U = {k: u for k, u in U.items() if last - u[3] <= 2}
            on = [u for u in U.values() if u[2] in team and u[2] != tank]
            ok = (hp.get(tank, 1) > 0 and on and q0 and math.dist(q, q0) < 1 and not any(u[2] == tank for u in U.values())
                  and all(math.dist(q, u[0]) > 6.5 for u in U.values()))
            if ok:
                n = min(on, key=lambda u: math.dist(q, u[0]))
                cur.append((last, math.dist(q, n[0]), n[0], n[1]))
            else:
                if len(cur) >= 8:
                    hurt = sum(dmg[x[0]] for x in cur)
                    out.append((len(cur), sc, '/'.join(r.split('/')[-2:]), cur[0][0], f'{cur[0][1]:.0f}->{cur[-1][1]:.0f}',
                                '动' if math.dist(cur[0][2], cur[-1][2]) > 3 else '站', hurt,
                                collections.Counter(x[3] for x in cur).most_common(2)))
                cur = []
            q0 = q
        last = s
        if c[7].startswith('pos:'):
            P[c[2]] = [float(x) for x in c[7][4:].split()[0].split(',')[:3]]
        elif c[7].startswith('unit:'):
            m = re.search(r'pos=(\S+) .*?alive=(\w+) combat=(\w+)', c[7])
            if m and m[2] == m[3] == 'true':
                U[c[2]] = ([float(x) for x in m[1].split(',')], c[5], c[3], s)
            else:
                U.pop(c[2], None)
        elif c[7].startswith('resource:'):
            hp[c[2]] = int(re.search(r'hp=(\d+)', c[7])[1])
        if c[1] == 'damage' and c[3] in team and c[3] != tank:
            dmg[s] += int(float(c[6]))
    return out


if __name__ == '__main__':
    rs = [r for b in sys.argv[1:] for r in glob.glob(b + '/realm*') if glob.glob(r + '/events.tsv.gz')]
    with ProcessPoolExecutor(5) as e:
        A = [x for o in e.map(job, rs) for x in o]
    print(len(rs), '场', len(A), '段', dict(collections.Counter(a[1] for a in A)))
    for a in sorted(A, key=lambda a: -a[0])[:40]:
        print(*a)
