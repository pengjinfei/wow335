"""Narjil casts and live web coverage, party damage, lowest tank HP in the 5 s CC window."""
from collections import Counter
import gzip
from pathlib import Path
import sys


def scan(lane):
    tank = start = landed = None
    web, guard, split, casts = set(), set(), set(), set()
    hp, damage = [], Counter()
    for row in gzip.open(lane/'events.tsv.gz','rt'):
        ms, kind, src, dst, spell, entry, amount, text = row.split('\t',7)
        t = int(ms)
        if text.startswith('tank_state:'):
            tank = src
        if entry == '28729' and 'casting=59365' in text:
            start = start or t
        if spell == '59365' and text.startswith('aura:on'):
            landed = landed or t
            web.add(src)
        if kind == 'spell' and spell=='64205':
            casts.add(t)
        if (landed and t>landed+5000) or (start and t>start+7000):
            break
        # Snapshot on the first sampled web, including other members in the same frame.
        if (not landed or t == landed) and spell in ('70940','64205'):
            active = guard if spell == '70940' else split
            if text.startswith('aura:on'):
                active.add(src)
            elif text.startswith('aura:off'):
                active.discard(src)
        if landed and src==tank and text.startswith('resource:hp='):
            cur,cap=map(int,text[12:].split()[0].split('/'))
            hp.append(round(cur*100/cap,1))
        if landed and kind=='damage' and entry in ('28729','28732','28733') and int(amount)>0:
            damage[dst]+=int(amount)
    print('/'.join(lane.parts[-3:]),'cast',start,'web',len(web),'DS',int(any(start and start-1200<=t<=start+2000 for t in casts)),'guard',len(guard) if landed else 0,'split',len(split) if landed else 0,'tankMin',min(hp,default=None),dict(damage))


for arg in map(Path, sys.argv[1:]):
    for lane in sorted(arg.glob('realm*')) or [arg]:
        scan(lane)
