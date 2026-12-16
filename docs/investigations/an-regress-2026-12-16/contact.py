"""Check the delay from the end of Hadronox's climb to the first party hit, and range failures."""
import gzip
import sys
from math import dist
from pathlib import Path

def scan(lane):
    boss = near = first = tank = None
    out = attempts = 0
    pos = None
    with gzip.open(lane/'events.tsv.gz','rt') as stream:
        for line in stream:
            ms,kind,s,d,spell,entry,value,text = line.split('\t',7)
            if text.startswith('tank_state:'):
                tank = s
            if s == tank and text.startswith('pos:'):
                pos = tuple(map(float,text[4:].split(',')))
            if entry == '28921' and text.startswith('unit:pos='):
                boss = s
                xyz = tuple(map(float,text[9:].split()[0].split(',')))
                if near is None and dist(xyz,(530.42,560.003,733.225)) < 6:
                    near = int(ms)
            if s == tank and d == boss and kind in ('damage','spell'):
                first = int(ms)
                break
    if (lane/'Playerbots.txt.gz').exists():
        with gzip.open(lane/'Playerbots.txt.gz','rt',errors='replace') as stream:
            for line in stream:
                out += 'Hadronox, spellid: 62124,' in line and 'result: 97' in line
                attempts += 'along=646 target=Hadronox attempt=' in line
    print(lane.parent.name,lane.name,'near',near,'first',first,'lag_s',
          round((first-near)/1000,2) if near and first else None,
          'range_97',out,'attempts',attempts,'tank_last',pos)

for root in map(Path,sys.argv[1:]):
    for lane in sorted(root.glob('realm*')) or [root]:
        scan(lane)
