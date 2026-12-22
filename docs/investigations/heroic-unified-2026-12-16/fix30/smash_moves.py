"""Count existing Dark Smash movement diagnostics. A duplicate is a rejected repeat, not a distinct attack."""
import gzip
import json
from pathlib import Path
import sys


def examine(lane):
    calls = moved = duplicate = close = rejected = 0
    with gzip.open(lane/'Playerbots.txt.gz','rt',errors='replace') as f:
        for line in f:
            if 'Ingvar diagnostic: get-behind' not in line or 'reason=dark_smash_front_cone ' not in line:
                continue
            if 'rejected bot=' in line:
                rejected += 1
            elif 'boss_dest_dist=' in line:
                calls += 1
                moved += 'moved=true' in line
                duplicate += 'duplicate=true' in line
                close += float(line.split('boss_dest_dist=')[1].split()[0]) < 3
    return [calls,moved,duplicate,close,rejected]


if __name__ == '__main__':
    root = Path(sys.argv[1])
    print('batch lane evaluated moved duplicate under3 rejected'.replace(' ', '\t'))
    for b in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
        for f in sorted((root/b).glob('realm*/terminal.json')):
            if json.loads(f.read_text())['scenario']!='heroic-uk-run-h5g' or not (f.parent/'Playerbots.txt.gz').exists():
                continue
            row = examine(f.parent)
            if (b,f.parent.name)==('hcure49','realm2'):
                assert row[3]==19, row
            if any(row):
                print(b,f.parent.name,*row,sep='\t')
