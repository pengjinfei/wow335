"""Separate requests written before Pull() from observed starts and successful throws."""
import gzip
import re
import sys
from pathlib import Path

REQUEST = re.compile(rb'^dungeon-run bot=(\S+) pull item=\d+ along=(\d+) target=(.*?) attempt=(\d+) progress=(\d+)', re.M)


def inspect(lane):
    with gzip.open(lane / 'Playerbots.txt.gz') as f:
        data = f.read()
    requests = list(REQUEST.finditer(data))
    for i, row in enumerate(requests):
        bot, along, name, attempt, progress = row.groups()
        end = requests[i+1].start() if i+1 < len(requests) else len(data)
        text = data[row.end():end]
        closed = re.search(rb'^pull end bot=' + re.escape(bot) + rb' target=(.*?) reason=(\S+) engaged_ms=(\d+)', text, re.M)
        finished = text.find(bot + b' A:pull end - OK')
        if finished >= 0:
            text = text[:finished + len(bot + b' A:pull end - OK')]
        def ok(action):
            return bot + b' A:' + action + b' - OK' in text
        flags = [ok(a) for a in (b'pull start', b'pull action', b'pull end')]
        los = b'target name: ' + name + b', spellid: 62124, bot name: ' + bot + b', result: 47'
        print(lane.parent.name, lane.name, int(along), int(attempt), int(progress), *map(int, flags),
              text.count(los), text.count(b' sidestep item='), name.decode().replace(' ', '_'),
              closed[2].decode() if closed else '-', int(closed[3]) if closed else '-',
              int(closed[1] == name) if closed else '-')


if __name__ == '__main__':
    root = Path(sys.argv[1])
    for b in sys.argv[2:]:
        for run in sorted((root/b).glob('realm*/terminal.json')):
            if 'heroic-uk-' in run.read_text():
                inspect(run.parent)
