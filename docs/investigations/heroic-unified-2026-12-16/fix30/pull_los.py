"""Count matched hand of reckoning LOS checks before a tank pull completes or ends."""
from collections import Counter
import gzip
import json
from pathlib import Path
import re
import sys

request = re.compile(rb'dungeon-run bot=(\S+) pull item=(\d+) along=(\d+) target=(.*?) attempt=(\d+) progress=(\d+)')
failed = re.compile(rb'CanCastSpell Check Failed. - target name: (.*?), spellid: (\d+), bot name: (.*?), result: 47$')


def inspect(lane):
    active, rejects = None, 0
    for line in gzip.open(lane/'Playerbots.txt.gz').read().splitlines():
        if b' pull item=' in line:
            match = request.search(line)
            if match:
                active = match.groups()
                rejects = 0
        elif active and b'spellid: 62124' in line and b'result: 47' in line:
            match = failed.search(line)
            if match and match[3] == active[0] and match[1] == active[3]:
                rejects += 1
        elif active and (line.startswith(active[0]+b' A:pull ') and (b'end - OK' in line or b'action - OK' in line)):
            yield active, rejects
            active = None
    if active:
        yield active, rejects


root = Path(sys.argv[1])
summary = Counter()
for batch in sys.argv[2:] or sorted(p.parent.name for p in root.glob('*/closure.json')):
    for run in sorted((root/batch).glob('realm*/terminal.json')):
        log = run.parent/'Playerbots.txt.gz'
        if not log.exists():
            continue
        key = json.loads(run.read_text())['scenario'].split('-')[1]
        pulls = list(inspect(run.parent))
        if not pulls:
            continue
        summary['runs'] += 1
        summary['requests'] += len(pulls)
        for (_, item, along, target, attempt, progress), n in pulls:
            if key == 'gd' and along == b'813':
                summary['gd813'] += 1
            if n:
                summary['rejected'] += 1
                print(batch, run.parent.name, key, int(along), int(attempt), int(progress), n, target.decode(errors='replace'))
print(dict(summary),file=sys.stderr)
