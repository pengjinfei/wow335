"""Read-only replay audit. Pass wow335-data/investigations/hol-run-2026-12-14."""
import csv
import gzip
import math
import re
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path


def scan(path):
    tank = healer = None
    pos, pack, engaged, statues, first, waves = {}, {}, {}, {}, {}, {}
    frames = defaultdict(set)
    swings, casts = defaultdict(list), defaultdict(list)
    sparks, idle = [], []
    counts = Counter()
    seen = set()
    starts700 = {}
    burst = defaultdict(deque)
    for line in gzip.open(path, 'rt'):
        t, kind, src, dst, spell, entry, amount, info = line.rstrip('\n').split('\t', 7)
        if kind == 'state':
            if info.startswith('tank_state:'):
                tank = src
            elif info.startswith('heal_actions:'):
                healer = src
            elif info.startswith('pos:'):
                pos[src] = tuple(map(float, info[4:].split(',')[:2]))
            elif info.startswith('team_stage:') and 'in_combat=0' in info:
                idle.append(int(t))
            elif info.startswith('creature_engage:'):
                spawn = int(re.search(r'spawn_id=(\d+)', info)[1])
                seen.add(spawn)
                if spawn in (126953, 126963, 126964):
                    pack[src] = 627
                elif spawn in (126954, 126955):
                    pack[src] = 655
                elif spawn in (126947, 126948, 126959):
                    pack[src] = 700
                    starts700.setdefault(spawn, int(t))
                elif spawn in (126982, 126898):
                    pack[src] = spawn
                if src in pack:
                    if pack[src] not in engaged and pack[src] in (655, 126898):
                        counts[f'nt{pack[src]}'] = int(dst != tank)
                    engaged.setdefault(pack[src], int(t))
                    if pack[src] == 700 and 'forward' not in counts:
                        counts['forward'] = sum(p != tank and math.dist(xy, (1340.7, -127.6)) < 12
                                                for p, xy in pos.items())
                if entry in ('28961', '28965'):
                    statues[src] = int(t), dst
                    wave = next((w for w in waves if abs(w - int(t)) <= 1000), int(t))
                    waves.setdefault(wave, set()).add(dst)
            elif src in pack and info.startswith('unit:') and 'alive=true combat=true' in info:
                frames[pack[src]].add(int(t))
        elif kind == 'spell':
            if spell == '59834' and entry == '28926':
                casts[src].append((int(t), dst))
            if pack.get(dst) == 126898 and 'miss=6 ' in info:
                counts['miss6'] += 1
        elif kind == 'damage':
            if spell == '59834' and entry == '28926' and dst in pos and dst != tank:
                sparks.append((int(t), src, dst, int(amount)))
                counts['far40'] += math.dist(pos[dst], pos[healer]) > 40
            if entry == '28585' and spell == '0' and dst in pos and dst != tank:
                if math.dist(pos[dst], pos[tank]) > 15:
                    counts['slag15'] += 1
                    counts['slag_positive'] += int(amount) > 0
            if int(amount) > 0:
                if dst in pos and dst != tank:
                    if spell == '59141' and pack.get(src) in (627, 655, 700):
                        counts[f'steam{pack[src]}'] += 1
                    if spell == '22424' and entry == '28585':
                        counts['slag_blast'] += 1
                    if spell == '59834' and entry == '28926':
                        hits = burst[dst]
                        hits.append((int(t), int(amount)))
                        while int(t) - hits[0][0] >= 1000:
                            hits.popleft()
                        counts['spark_peak'] = max(counts['spark_peak'], sum(v for _, v in hits))
                if src in pos and dst in statues:
                    first.setdefault(dst, (int(t), src))
                if dst in pos and spell in ('0', '52890'):
                    swings[src].append((int(t), dst))
        elif kind == 'death':
            counts['deaths'] += 1
    counts['waves'] = len(waves)
    counts['absent700'] = len({126947, 126948, 126959} - seen)
    counts['non_tank_waves'] = sum(bool(v - {tank}) for v in waves.values())
    for uid, (start, target) in statues.items():
        if target != tank or uid not in first:
            continue
        hit_time, actor = first[uid]
        key = 'tank' if actor == tank else 'other'
        counts[key] += 1
        counts[key + '_hit'] += any(hit_time < t <= start + 10000 and d != tank for t, d in swings[uid])
    for uid, group in pack.items():
        if group == 126898:
            hits = [t for t, d in swings[uid] if d != tank]
            counts['berserker'] = int(bool(hits))
            counts['triple'] = int(any(t2 - t <= 100 and d == d1 == d2 != tank
                                       for (t, d), (_, d1), (t2, d2) in
                                       zip(swings[uid], swings[uid][1:], swings[uid][2:])))
    overlap = frames[627] & frames[655]
    counts['frames'] = len(overlap)
    counts['first_ms'] = min(overlap, default=0)
    if 655 in engaged and 627 in engaged:
        counts['old15'] = int(abs(engaged[655] - engaged[627]) < 15000)
    if 700 in engaged and 126982 in engaged:
        a, b = engaged[700], engaged[126982]
        counts['boss'] = int(a < b and not any(a < t < b for t in idle))
        counts['early700'] = int(b < max(starts700.values()))
        counts['overlap700'] = len(frames[700] & frames[126982])
    assert counts['absent700'] + len(starts700) == 3
    for t, src, dst, damage in sparks:
        targets = [d for when, d in casts[src] if abs(when - t) <= 10]
        counts['spark'] += 1
        counts['damage'] += damage
        if len(targets) != 1:
            counts['unmatched'] += 1
        elif dst != targets[0]:
            counts['bounce'] += 1
            counts['bounce_damage'] += damage
    assert tank and healer and counts['bounce'] + counts['unmatched'] <= len(sparks)
    assert counts['spark_peak'] <= counts['damage']
    return counts


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    keys = ('deaths old15 frames first_ms forward boss waves non_tank_waves tank tank_hit other other_hit '
            'berserker triple miss6 spark far40 unmatched bounce damage bounce_damage slag15 slag_positive '
            'nt655 steam627 steam655 steam700 absent700 nt126898 slag_blast spark_peak early700 overlap700').split()
    out.writerow(['batch', 'realm', *keys])
    for batch in sys.argv[2:] or [f"b{i}" for i in range(1, 25)]:
        for realm in range(1, 9):
            values = scan(Path(sys.argv[1]) / f'{batch}/realm{realm}/events.tsv.gz')
            out.writerow([batch.removeprefix("b"), realm, *(values[k] for k in keys)])
