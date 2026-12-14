"""Twilight hall chain pulls: seconds from pack 1182's first engage to 1280's and 1185's first engage (<30 s = chained),
the first victim of the chained pack, and member deaths in the 90 s after 1182. Usage: chain1182.py <realm dirs...>"""
import gzip, re, sys, collections
P = {'1182': {'131943', '131995', '132057'}, '1280': {'131940', '131990', '131991', '132053'},
     '1185': {'131944', '131996', '132060'}}
MEM = {'1091', '1092', '1093', '1094', '1095'}
c = collections.Counter(); dd = collections.Counter()
for d in sys.argv[1:]:
    first, victim, deaths = {}, {}, []
    for line in gzip.open(f'{d}/events.tsv.gz', 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 8: continue
        if p[1] == 'death' and p[2] in MEM: deaths.append(int(p[0]))
        if 'creature_engage' not in p[7]: continue
        m = re.search(r'spawn_id=(\d+)', p[7])
        for k, v in P.items():
            if m and m.group(1) in v and k not in first:
                first[k] = int(p[0]); victim[k] = re.search(r'victim=(\S+)', p[7]).group(1)
    if '1182' not in first: continue
    t = first['1182']
    ch = tuple(k for k in ('1280', '1185') if k in first and -5000 < first[k] - t < 30000)
    n = sum(1 for x in deaths if t <= x <= t + 90000)
    c[ch] += 1; dd[ch] += n
    if ch: print(d, ch, {k: (round((first[k] - t) / 1000), victim[k]) for k in ch}, 'deaths', n)
for k in c: print('chained', k or '-', 'runs', c[k], 'deaths90', dd[k])
