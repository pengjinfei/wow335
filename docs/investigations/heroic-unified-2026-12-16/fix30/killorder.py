"""Check transfers from a dead skull to a noncombat target with another marked enemy left in combat."""
import gzip
import re
import sys
from collections import Counter
from pathlib import Path

transfer = re.compile(rb'cc skull: .*?Low: (\d+) new=.*?Low: (\d+) tankCombat=true targetCombat=false')
waiting = re.compile(rb'cc last: .*? leaves .*? \((\d+)\) alone, skull on .*? \((\d+)\) combat=false')
moved = re.compile(rb'cc skull: .*?Low: (\d+) new=.*?Low: (\d+) tankCombat=true targetCombat=(true|false)')
counts = Counter()
for batch in sys.argv[1:]:
    for log in sorted(Path(batch).glob('realm*/Playerbots.txt.gz')):
        counts['runs'] += 1
        old, pairs = {}, Counter()
        changes = {}
        for line in gzip.open(log):
            if line.startswith(b'cc skull:'):
                old.clear()
                if m := moved.match(line):
                    changes[m[1]] = m[2]
                if m := transfer.match(line):
                    old[m[2]] = m[1]
                    counts['inactive'] += 1
            elif (m := waiting.match(line)) and m[2] in old:
                pairs[old[m[2]], m[2], m[1]] += 1
        if not changes:
            continue
        dead, engaged, sap = {}, {}, {}
        held, windows = {}, []
        for line in gzip.open(log.with_name('events.tsv.gz')):
            t, kind, src, dst, spell, _, _, detail = line.split(b'\t', 7)
            if kind != b'state' and kind != b'spell':
                continue
            if spell in (b'51724', b'12826', b'51514', b'10955'):
                if detail.startswith(b'aura:on'):
                    held[src] = spell
                if detail.startswith(b'aura:off') and held.get(src) == spell:
                    del held[src]
            if kind == b'spell' and spell == b'51724' and b'miss=0' in detail:
                sap[dst] = int(t)
            if detail.startswith(b'creature_engage:'):
                engaged.setdefault(src, int(t))
            if detail.startswith(b'unit:pos') and b'alive=false' in detail:
                if src in changes and src not in dead and changes[src] in held:
                    for idle, aura in held.items():
                        if aura != b'51724' or idle in engaged:
                            continue
                        for active_target in held:
                            if (active_target != src and active_target in engaged and active_target not in dead
                                    and changes[src] in (idle, active_target)):
                                windows.append((src, idle, active_target))
                dead.setdefault(src, int(t))
                held.pop(src, None)
        for prev, idle, active_target in windows:
            counts['sap_first' if changes[prev] == idle else 'engaged_first'] += 1
            print(*log.parts[-3:-1], 'overlap', int(prev), '->', int(changes[prev]),
                  'sap', int(idle), 'engaged', int(active_target), 'deaths', dead.get(idle), dead.get(active_target))
        for (prev, new, other), n in pairs.items():
            when = dead.get(prev, -1)
            active = engaged.get(other, 10**9) <= when < dead.get(other, 10**9)
            sapped = when - 60000 <= sap.get(new, -100000) <= when
            counts['pairs'] += 1
            counts['already_engaged'] += active
            counts['also_sapped'] += active and sapped
            if active or n > 50:
                print(*log.parts[-3:-1], int(prev), '->', int(new), 'held', int(other), 'checks', n,
                      'active', active, 'sap', sapped, 'at', when, 'next', engaged.get(new))
print(dict(counts))
