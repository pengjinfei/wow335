# 每次灾祸命中前最后一个血量采样（3 秒内）与命中后最低血；按批次新旧分组；bane.py dirs
import sys, gzip, re, glob, collections, statistics
from concurrent.futures import ProcessPoolExecutor


def job(d):
    try:
        if 'heroic-fos' not in open(d + '/request.json').read():
            return
        g = {}
        for r in glob.glob(d + '/rosters/*slot-*.tsv'):
            kv = dict(l.rstrip('\n').split('\t', 1) for l in open(r) if '\t' in l)
            g[re.search(r'Low: (\d+)', kv['guid'])[1]] = kv['spec'].split('_')[0]
        hp = {}
        out = []
        death = []
        for l in gzip.open(d + '/events.tsv.gz', 'rt', errors='replace'):
            c = l.rstrip('\n').split('\t')
            if len(c) < 8 or not c[0].isdigit():
                continue
            t = int(c[0]) / 1000
            m = re.match(r'resource:hp=(\d+)/(\d+)', c[7])
            if m and c[2] in g:
                hp[c[2]] = (t, int(m[1]), int(m[2]))
            if c[1] == 'damage' and c[4] == '69050' and c[3] in g and c[3] in hp:
                h = hp[c[3]]
                if t - h[0] < 3 and h[2]:
                    out.append((g[c[3]], h[1] / h[2], int(float(c[6])) / h[2]))
            if c[1] == 'death' and c[2] in g:
                death.append((round(t), g[c[2]]))
        return d.split('/')[-2], d[-6:], out, death
    except Exception:
        return


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as e:
        R = [r for r in e.map(job, sys.argv[1:], chunksize=8) if r]
    new = lambda b: bool(re.match(r'[lhw](full|pass)(6[5-9]|7\d)', b))
    for lab, rs in (('old', [r for r in R if not new(r[0])]), ('new', [r for r in R if new(r[0])])):
        print(lab, len(rs), 'runs, runs with deaths', [(r[0], r[1], r[3]) for r in rs if r[3]][:12])
        by = collections.defaultdict(list)
        for r in rs:
            for s, b, k in r[2]:
                by[s].append((b, k))
        for s, v in by.items():
            print('  ', s, len(v), 'hp before median %.2f, below 0.7: %d, below 0.5: %d; hit median %.2f max %.2f' % (
                statistics.median(x[0] for x in v), sum(x[0] < .7 for x in v), sum(x[0] < .5 for x in v),
                statistics.median(x[1] for x in v), max(x[1] for x in v)))
