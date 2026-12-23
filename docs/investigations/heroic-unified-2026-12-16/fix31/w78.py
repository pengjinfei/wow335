# 每次干等：任意憎恶背后是否全部条件可站，否则被哪条挡；w78.py dirs
import sys, math, collections, bisect, gzip, re, difflib
from concurrent.futures import ProcessPoolExecutor
from h75 import *


def job(d):
    g, rg, tk, P, U, cast, hit, spray = load(d)
    N = collections.defaultdict(list)
    for l in gzip.open(d + '/events.tsv.gz', 'rt', errors='replace'):
        c = l.rstrip('\n').split('\t')
        if len(c) > 7 and c[5] in ('36954', '36955', '37554') and c[7].startswith('unit:pos'):
            m = re.match(r'unit:pos=(\S+) ', c[7])
            N['LK' if c[5] == '36954' else 'LD'].append((int(c[0]),) + tuple(map(float, m[1].split(','))))
    L, W, n = [], [], 0
    for l in gzip.open(d + '/Playerbots.txt.gz', 'rt', errors='replace'):
        n += 1
        m = re.search(r'cnfive A:(.+?) - (OK)', l)
        if m and m[1] in ACT:
            L.append((n, ACT[m[1]]))
        elif l.startswith('melee-back') and 'waits' in l:
            W.append(n)
    sm = difflib.SequenceMatcher(None, [x[1] for x in L], [x[1] for x in cast], autojunk=False)
    A = sorted((L[a + i][0], cast[b + i][0]) for a, b, k in sm.get_matching_blocks() for i in range(k))
    xs = [a[0] for a in A]
    sng = [(t, k) for t, k, v, s in hit if s != '51723' and k in U]
    C = collections.Counter()
    for n in W:
        i = bisect.bisect(xs, n)
        if not 0 < i < len(A) or A[i][1] - A[i - 1][1] >= 30000:
            C['no time'] += 1
            continue
        (n0, t0), (n1, t1) = A[i - 1], A[i]
        t = t0 + (t1 - t0) * (n - n0) / (n1 - n0)
        j = bisect.bisect(sng, (t,))
        T = sng[j][1] if j < len(sng) and sng[j][0] - t < 15000 else None
        tu = at(U[T], t) if T else None
        if not tu:
            C['?'] += 1
            continue
        kind = 'abom ' if tu[6] == '37069' else 'small'
        cl = cleaves(U, P, rg, t)
        ld, lk = at(N['LD'], t, 5000), at(N['LK'], t, 5000)
        why = collections.Counter()
        ok = False
        for k, x, y, o, v, arr in cl:
            for a in (.75, 1, 1.25):
                p = (x + 4.5 * math.cos(o + a * math.pi), y + 4.5 * math.sin(o + a * math.pi))
                bad = []
                if infr(cl, *p):
                    bad.append('front')
                if any(math.dist(p, s[1:3]) < 3 for s in cl):
                    bad.append('3yd')
                if ld and math.dist(p, ld[1:3]) > 31:
                    bad.append('leash')
                if lk and p[0] - lk[1] + p[1] - lk[2] > 12:
                    bad.append('zap')
                if bad:
                    why['+'.join(bad)] += 1
                else:
                    ok = True
        C[f'{kind} any back free={ok}' + ('' if ok else ' blocked: ' + (why.most_common(1)[0][0] if why else 'no cleave')) + ('' if ld else ' (no leader sample)')] += 1
    return C


if __name__ == '__main__':
    T = collections.Counter()
    n = 0
    with ProcessPoolExecutor(4) as e:
        for c in e.map(job, sys.argv[1:]):
            n += 1
            T += c
    print(n)
    for k, v in T.most_common(20):
        print(f'{v/n:7.1f}', k)
