"""Separate the recorded charge destination from actual movement of the Drakkari Elemental."""
from pathlib import Path
import gzip
import json
import re
import sys


def inspect(lane):
    casts, samples = [], {}
    with gzip.open(lane/'events.tsv.gz','rb') as f:
        for line in f:
            if b'\t29573\t' not in line:
                continue
            t, kind, src, _, spell, entry, _, detail = line.decode().split('\t',7)
            if entry != '29573':
                continue
            if kind == 'spell' and spell == '54801':
                match = re.search(r'dst=[^, ]+,[^, ]+,([\d.-]+)', detail)
                casts.append((int(t),src,float(match[1]) if match else None))
            elif detail.startswith('unit:pos='):
                samples.setdefault(src, []).append((int(t),float(detail.split()[0].split(',')[2])))
    for t,src,dst in casts:
        rows = samples.get(src, [])
        before = [z for u,z in rows if t-1200<=u<t]
        after = [z for u,z in rows if t<=u<=t+5000]
        yield [src,t,dst,before[-1] if before else None,min(after) if after else None]


if __name__ == '__main__':
    print('batch lane end unit castMs dstZ beforeZ min5Z'.replace(' ','\t'))
    for p in sorted(Path(sys.argv[1]).glob('*/realm*/terminal.json')):
        if len(sys.argv)>2 and p.parent.parent.name not in sys.argv[2:]:
            continue
        if not (p.parent/'events.tsv.gz').is_file():
            continue
        j = json.loads(p.read_text())
        if j['scenario']!='heroic-gd-run-h5g':
            continue
        rows = list(inspect(p.parent))
        if p.parent.parent.name=='lring57' and p.parent.name=='realm8':
            assert ['359',701064,120.54,142.78,118.23] in rows
        for row in rows or [[None]*5]:
            print(p.parent.parent.name,p.parent.name,j['terminal_row'].split('\t')[3],
                  *['-' if x is None else x for x in row],sep='\t')
