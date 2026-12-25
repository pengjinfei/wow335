# 一轮全量的逐场结果：results.py <轮> → results-round<轮>full.tsv，并打印汇总。deaths 数事件里的队员死亡
import glob, gzip, json, os, re, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

D = Path.home() / 'IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16'


def job(d):
    dun = re.search(r'heroic-(\w+?)5?-run', open(d + '/request.json').read())[1]
    f = open(d + '/terminal.tsv').read().split('\n')[0].split('\t')
    k = next(i for i, x in enumerate(f) if x in ('kill', 'wipe', 'aborted', 'timeout'))
    team = {re.search(r'Low: (\d+)', open(r).read())[1] for r in glob.glob(d + '/rosters/*slot-*.tsv')}
    dead = 0
    for l in gzip.open(d + '/events.tsv.gz', 'rt', errors='replace'):
        c = l.split('\t', 3)
        dead += c[1] == 'death' and c[2] in team
    b, r = d.split('/')[-2:]
    return b, r[5:], dun, f[0], f[k], f[k + 1], dead


if __name__ == '__main__':
    n = sys.argv[1]
    ds = [d for d in sorted(glob.glob(f'{D}/[lhw]full{n}[0-9]/realm*')) if os.path.exists(d + '/terminal.tsv')]
    with ProcessPoolExecutor(5) as e:
        R = list(e.map(job, ds))
    out = Path(__file__).with_name(f'results-round{n}full.tsv')
    out.write_text('batch\trealm\tdungeon\trun\tresult\tduration_ms\tdeaths\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in R))
    print(n, len(R), Counter(r[4] for r in R), '零死亡', sum(r[6] == 0 and r[4] == 'kill' for r in R), [r for r in R if r[6] or r[4] != 'kill'])
