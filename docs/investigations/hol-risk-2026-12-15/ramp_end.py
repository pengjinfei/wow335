"""Track the first pull-end reason for item 26 before dispatching the next item."""
import csv, gzip, re, sys
from pathlib import Path

def first(f):
    bot = None
    for line in gzip.open(f, 'rt', errors='replace'):
        if ' pull item=' in line:
            m = re.search(r'dungeon-run bot=(\S+) pull item=(\d+) along=(\d+)', line)
            if m and m.groups()[1:] == ('26','627'):
                bot=m[1]
            elif m and bot == m[1]:
                break
        if bot and line.startswith('pull end bot=' + bot + ' '):
            m = re.search(r'target=(.*?) reason=(\S+) engaged_ms=(\d+) dist=(\S+)', line)
            assert m, f
            return list(m.groups())
    return ['', '', '', '']

if __name__=='__main__':
    w=csv.writer(sys.stdout, lineterminator='\n')
    w.writerow('batch realm target reason engaged_ms dist'.split())
    for b in map(Path,sys.argv[1:]):
        files=sorted(b.glob('realm*/Playerbots.txt.gz'))
        assert len(files)==8
        for f in files:
            w.writerow([b.name,f.parent.name,*first(f)])
