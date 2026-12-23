"""Audit all recorded Azjol drops. Only count a rebound after a measured descent into the pool."""
import gzip
import json
import re
import sys
from pathlib import Path

def check(lane):
    falling, landed, resumed, rebound = set(), set(), set(), set()
    retired, unstealth, airborne, falls = set(), set(), set(), {}
    with gzip.open(lane/'events.tsv.gz','rt',errors='replace') as events:
        for line in events:
            if '\t1784\t' in line and '\taura:off' in line:
                who = line.split('\t', 3)[2]
                if who in airborne:
                    unstealth.add(who)
            if '\tpos:' not in line and '\tfall_detect:' not in line:
                continue
            _, _, who, _, _, _, _, msg = line.split('\t',7)
            if msg.startswith('fall_detect:'):
                if 'motion_type=16 spline=true spline_dest=530.00,553.00,288.' in msg:
                    airborne.add(who)
                if re.search(r'motion_type=8 spline=true spline_dest=[^,]+,[^,]+,6[34]\d\.',msg) and who in falling:
                    resumed.add(who)
                continue
            x,y,z = map(float,msg[4:].split(',')[:3])
            if (x-530)**2+(y-553)**2 > 35**2:
                continue
            if 320 < z < 580 and who not in landed:
                falling.add(who)
            if z < 300 and who in falling:
                landed.add(who)
                airborne.discard(who)
            if z > 320 and who in landed:
                rebound.add(who)
    assert rebound <= landed <= falling
    with gzip.open(lane/'Playerbots.txt.gz','rb') as log:
        for line in log:
            if line.startswith(b'route-drop bot='):
                bot = line.split()[1]
                if b' falls from ' in line:
                    falls[bot] = falls.get(bot, 0)+1
                elif b' retired point before fall' in line:
                    retired.add(bot)
    return len(retired), sum(n-1 for n in falls.values()),len(unstealth),len(falling), len(landed), ','.join(sorted(resumed)) or '-', ','.join(sorted(rebound)) or '-'

print('lane','end','retired','repeatFalls','unstealth','descending','pool','pointToRim','riseAbove320',sep='\t')
for file in sorted(Path(sys.argv[1]).glob('*/realm*/terminal.json')):
    run = json.loads(file.read_text())
    if len(sys.argv)>2 and file.parent.parent.name not in sys.argv[2:]:
        continue
    if run['scenario'] == 'heroic-an-run-h5g' and (file.parent/'events.tsv.gz').exists():
        print(file.parent.relative_to(sys.argv[1]),run['terminal_row'].split('\t')[3],*check(file.parent),sep='\t')
