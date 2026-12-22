"""Unengaged pull timeouts with an approach, and Gundrak patrol separation."""
import gzip
import json
import math
from pathlib import Path
import re
import sys


def inspect(lane, key):
    lead = b''
    reached = active = False
    caps = with_reach = cancelled = 0
    with gzip.open(lane/'Playerbots.txt.gz') as f:
        for s in f:
            if s.startswith(b'dungeon-run bot=') and b' pull item=' in s:
                lead = s.split()[1][4:] + b' A:'
                reached, active = False, True
            elif s.startswith(b'pull approach cancelled '):
                cancelled += 1
            elif active and s.startswith(lead + b'reach pull - OK'):
                reached = True
            elif active and s.startswith(b'pull end bot='):
                active = False
                if b'reason=cap engaged_ms=0 ' in s:
                    caps += 1
                    with_reach += int(reached)
    if key != 'gd':
        return [caps, with_reach, cancelled, '-', '-', '-']
    roles = {}
    for f in lane.glob('rosters/*-slot-*.tsv'):
        r = dict(line.split('\t', 1) for line in f.read_text().splitlines() if '\t' in line)
        roles[r['guid'].split()[-1]] = r['spec'].split('_')[0]
    start = second = None
    pos, gaps = {}, []
    with gzip.open(lane/'events.tsv.gz','rt') as f:
        for line in f:
            t, _, src, _, _, _, _, info = line.split('\t', 7)
            t = int(t)
            if info.startswith('creature_engage:'):
                if start is None and 'spawn_id=127069 ' in info:
                    start = t
                if second is None and re.search(r'spawn_id=1270(52|53|57|63) ', info):
                    second = t
            role = roles.get(src)
            if role in ('priest','paladin') and info.startswith('pos:'):
                pos[role] = t, tuple(map(float,info[4:].split(',')))
                if len(pos)==2:
                    (a,p),(b,q) = pos.values()
                    if abs(a-b)<100:
                        gaps.append((t,math.dist(p,q)))
    window = [v for t,v in gaps if start and start-5000 <= t < start+22000]
    return [caps, with_reach, cancelled, second-start if second and start else '-',
            round(max(window),1) if window else '-', sum(d>40 for d in window)]


if __name__ == '__main__':
    print('batch lane key caps reachCaps stopped gapMs maxDist over40'.replace(' ', '\t'))
    for batch in sys.argv[2:]:
        root = Path(sys.argv[1])/batch
        assert (root/'closure.json').exists()
        for p in sorted(root.glob('realm*/terminal.json')):
            key = json.loads(p.read_text())['scenario'].split('-')[1]
            row = inspect(p.parent, key)
            if batch == 'wfull563' and p.parent.name == 'realm2':
                assert row[1] and row[3] == 521 and row[4]>68 and row[5]==19, row
            print(batch, p.parent.name, key, *row, sep='\t')
