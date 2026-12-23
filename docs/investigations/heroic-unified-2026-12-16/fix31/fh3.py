# 指定怪组逐场：首击目标、怪和各人位置、之前最后一次对敌施法；fh3.py <副本> <spawn,...> dirs
import sys, gzip, re, glob, math, collections
from concurrent.futures import ProcessPoolExecutor

Q, SP = sys.argv[1], set(sys.argv[2].split(','))


def job(d):
    try:
        if 'heroic-' + Q not in open(d + '/request.json').read():
            return
        g = {}
        for r in glob.glob(d + '/rosters/*slot-*.tsv'):
            kv = dict(l.rstrip('\n').split('\t', 1) for l in open(r) if '\t' in l)
            g[re.search(r'Low: (\d+)', kv['guid'])[1]] = kv['spec'].split('_')[0]
        tk = next(k for k, v in g.items() if v == 'paladin')
        P = {}
        cast = None
        for l in gzip.open(d + '/events.tsv.gz', 'rt', errors='replace'):
            c = l.rstrip('\n').split('\t')
            if len(c) < 8 or not c[0].isdigit():
                continue
            t = int(c[0]) / 1000
            if c[1] == 'state' and c[2] in g and c[7].startswith('pos:'):
                P[c[2]] = tuple(map(float, c[7][4:].split(',')))
            if c[1] == 'spell' and c[2] in g and c[3] not in g and c[3] != '0':
                cast = (round(t, 1), g[c[2]], c[4])
            if c[7].startswith('creature_engage'):
                m = re.search(r'spawn_id=(\d+)', c[7])
                if m and m[1] in SP and P.get(tk):
                    q = tuple(map(float, re.search(r'pos=([-\d.]+),([-\d.]+)', c[7]).groups()))
                    pos = {g[k]: (tuple(map(round, P[k][:2])), round(math.dist(P[k][:2], q))) for k in P}
                    return d[-18:], round(t), g.get(c[3], '?'), tuple(map(round, q)), pos, cast and (round(t - cast[0], 1),) + cast[1:]
    except Exception:
        return


if __name__ == '__main__':
    with ProcessPoolExecutor(6) as e:
        R = [r for r in e.map(job, sys.argv[3:], chunksize=8) if r]
    print(len(R), collections.Counter(r[2] for r in R))
    for r in R[:12]:
        print(r)
