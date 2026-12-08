# Per run: result, biggest single route-progress jump (from -> to, time), and Playerbots-log signals of members left behind.
import gzip, sys, os, re
for d in sys.argv[1:]:
    term = open(d + '/terminal.tsv').read().split('\t') if os.path.exists(d + '/terminal.tsv') else ['?'] * 7
    prev, jump = None, (0, 0, 0, 0)
    for l in gzip.open(d + '/events.tsv.gz', 'rt'):
        i = l.find('route_progress:along=')
        if i < 0: continue
        a = float(l[i + 21:].split(' ', 1)[0])
        if prev is not None and a - prev > jump[0]: jump = (a - prev, prev, a, int(l.split('\t', 1)[0]) // 1000)
        prev = a
    hold = follow = 0
    p = d + '/Playerbots.txt.gz'
    if os.path.exists(p):
        for l in gzip.open(p, 'rt', errors='replace'):
            if 'hold never gathered' in l: hold += 1
    print(f"{d}\t{term[3]}\t{term[6].strip()[:60] if len(term) > 6 else ''}\tjump={jump[0]:.0f} {jump[1]:.0f}->{jump[2]:.0f} @{jump[3]}s\thold_skip={hold}")
