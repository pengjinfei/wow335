"""Classify Living Bomb casts using the last observed creature state, not reconstructed action choices."""
import csv
import gzip
import re
import sys
from pathlib import Path


def scan(f):
    tank = None
    seen, last, spawn, first = {}, {}, {}, {}
    for row in gzip.open(f, 'rt'):
        ms, kind, src, dst, spell, entry, val, x = row.rstrip('\n').split('\t', 7)
        t = int(ms)
        if kind == 'state':
            if x.startswith('tank_state:'):
                tank = src
            elif entry in ('28961', '28965', '28579'):
                if x.startswith('creature_engage:'):
                    seen[src] = t
                    spawn[src] = re.search(r'spawn_id=(\d+)', x)[1]
                elif x.startswith('unit:pos=') and 'alive=true combat=true' in x:
                    last[src] = (t, dst, dict(re.findall(r' t\d+=(\d+):(\d+)', x)))
        if kind == 'damage' and dst in seen and src == tank and int(val) > 0:
            first.setdefault(dst, t)
        if kind == 'spell' and spell == '55360' and dst in seen:
            when, victim, threat = last.get(dst, (0, None, {}))
            fresh = seen[dst] <= when <= t and t-when <= 1100
            # A measured tank threat below 10000 cannot cover the AoE margin, even at zero mage threat.
            low = fresh and victim == tank and tank in threat and int(threat[tank]) < 10000
            yield [spawn[dst], t, t-seen[dst], int(fresh), int(low), int(dst not in first)]


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('batch realm spawn ms elapsed fresh low before_tank'.split())
    for b in map(Path, sys.argv[1:]):
        files = sorted(b.glob('realm*/events.tsv.gz'))
        assert len(files) == 8
        for f in files:
            for row in scan(f):
                out.writerow([b.name, f.parent.name, *row])
