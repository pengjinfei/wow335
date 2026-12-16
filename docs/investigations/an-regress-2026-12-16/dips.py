"""Each dip below 40% (tank included), with recent hits, Fixate and Blinding Webs."""
from collections import Counter, defaultdict
import gzip
from pathlib import Path
import sys


def scan(lane):
    recent, last, low, fixate, webs = defaultdict(list), {}, {}, {}, {}
    for line in gzip.open(lane/'events.tsv.gz', 'rt'):
        t, kind, src, dst, spell, entry, amount, text = line.rstrip('\n').split('\t', 7)
        t = int(t)/1000
        if kind == 'spell' and spell == '52537':
            fixate[src] = (dst,t)
        if text.startswith('aura:on') and spell == '59365':
            webs[src] = t
        if kind == 'damage' and dst in last and int(amount):
            recent[dst].append((t, entry, spell, int(amount)))
        if not text.startswith('resource:hp='):
            continue
        hp, cap = map(int, text[12:].split()[0].split('/'))
        last[src] = hp / cap
        if src not in low and 0 < last[src] < .4:
            hits = Counter()
            for sec, npc, ability, dmg in recent[src]:
                if sec >= t-5:
                    hits[f'{npc}/{ability}'] += dmg
            notes = []
            if src in fixate and t-fixate[src][1] < 20:
                notes.append('fixate+%.1f'%(t-fixate[src][1]))
            notes.extend(f'web:{who}' for who, sec in webs.items() if t-sec <= 5)
            low[src] = [t, last[src], hits.most_common(4), notes]
        if src in low:
            low[src][1] = min(low[src][1], last[src])
            if not hp or last[src] >= .4:
                begin, pct, hits, notes = low.pop(src)
                print(lane.parent.name, lane.name, src, '%d-%d'%(begin,t), '%.1f%%'%(100*pct), hits, *notes)


for arg in map(Path,sys.argv[1:]):
    for lane in sorted(arg.glob('realm*')) or [arg]:
        scan(lane)
