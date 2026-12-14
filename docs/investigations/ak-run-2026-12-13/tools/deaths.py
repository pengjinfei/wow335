"""List every death in AK full-run realm dirs: along, victim spec, killer entry, top damage spells in the last 10 s."""
import gzip, sys, glob, os, collections
for d in sys.argv[1:]:
    specs = {}
    for f in glob.glob(os.path.join(d, 'rosters', '*.tsv')):
        kv = dict(l.rstrip('\n').split('\t', 1) for l in open(f) if '\t' in l)
        specs[kv['guid'].split('Low: ')[-1]] = kv.get('spec', '?')
    term = open(os.path.join(d, 'terminal.tsv')).read().strip().split('\n')[-1].split('\t')[3] if os.path.exists(os.path.join(d, 'terminal.tsv')) else '?'
    along = 0; dmg = collections.defaultdict(list)
    for line in gzip.open(os.path.join(d, 'events.tsv.gz'), 'rt'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 7: continue
        t = int(p[0])
        if p[1] == 'state' and p[7:] and p[7].startswith('route_progress:along='):
            along = int(p[7].split('=')[1].split()[0])
        elif p[1] == 'damage':
            dmg[p[3]].append((t, p[4], p[5], int(p[6])))
        elif p[1] == 'death' and p[2] in specs:
            v = p[2]; w = [x for x in dmg[v] if t - 10000 <= x[0] <= t]
            by = collections.Counter()
            for _, sp, ent, a in w: by[(sp, ent)] += a
            top = ' '.join(f'{sp}/{ent}:{a}' for (sp, ent), a in by.most_common(3))
            pos = p[7].split('unit_pos=')[1].split()[0] if 'unit_pos=' in p[7] else '?'
            print(f'{d}\t{term}\t{t//1000}\t{along}\t{specs[v]}\t{pos}\t{top}')
