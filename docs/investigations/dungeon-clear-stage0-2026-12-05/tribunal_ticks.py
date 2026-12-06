"""Tribunal slow pickups, tick by tick: the tank's AI ticks between a wave's first contact and the tank's first hit.

Playerbots.txt has no clock; tribunal-ranged-probe lines carry app_ms (~1.3 s apart). Tank ticks get the time of the
surrounding probe lines (interpolated by order). The app_ms -> events rel_ms offset comes from the probe's add count
rising right after each tribunal_add_spawn. Run from the repo root: tribunal_ticks.py <batch dir>..."""
import bisect
import collections
import gzip
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, 'docs/investigations/dungeon-clear-stage0-2026-12-05')
sys.path.insert(0, 'tools/runlab')
import tribunal_pickup  # noqa: E402

PROBE = re.compile(r"^tribunal-ranged-probe app_ms=(\d+) bot=\S+ attackers=\d+ adds=(\d+)")
ASSIST = re.compile(r"^tribunal-tank-assist bot=(\S+) attackers=(\d+) current=(\d+) tank_target=(\d+) active=(\w+)")
ACTION = re.compile(r"^(\S+) A:(.+?) - (\w+)$")


def ticks(path):
    """Tank ticks [(app_ms, assist tuple or None, [ok actions], [all action results])] and probe add-count edges."""
    lines = [l.rstrip('\n') for l in gzip.open(path, 'rt', errors='replace')]
    tank = next((m[1] for l in lines if (m := ASSIST.match(l))), None)
    out, probes, edges, prev_adds = [], [], [], 0
    cur = None
    for l in lines:
        if (m := PROBE.match(l)):
            app, adds = int(m[1]), int(m[2])
            probes.append((len(out), app))
            if adds > prev_adds:
                edges.append(app)
            prev_adds = adds
        elif l == f"{tank} --- AI Tick ---":
            cur = [None, None, [], []]
            out.append(cur)
        elif cur is not None and (m := ASSIST.match(l)) and m[1] == tank:
            cur[1] = (m[3], m[4], m[5] == 'true')
        elif cur is not None and (m := ACTION.match(l)) and m[1] == tank:
            cur[3].append((m[2], m[3]))
            if m[3] == 'OK':
                cur[2].append(m[2])
    # time each tick by its position between probe lines
    for (i0, a0), (i1, a1) in zip(probes, probes[1:]):
        for k in range(i0, i1):
            out[k][0] = a0 + (a1 - a0) * (k - i0 + 0.5) / max(i1 - i0, 1)
    return [t for t in out if t[0] is not None], edges


def offset(edges, spawns):
    """app_ms - rel_ms: the largest shift that still puts a probe add-count rise within 1.4 s after most spawns."""
    best = None
    for o in {e - s for e in edges for s in spawns}:
        score = sum(any(s + o <= e <= s + o + 1400 for e in edges) for s in spawns)
        if best is None or (score, o) > best:
            best = (score, o)
    return best[1] if best and best[0] >= max(2, len(spawns) // 2) else None


def main():
    rows = collections.defaultdict(list)
    for b in sys.argv[1:]:
        for ev in sorted(Path(b).glob('realm*/events.tsv.gz')):
            pb = ev.parent / 'Playerbots.txt.gz'
            if not pb.exists():
                continue
            spawns = sorted({int(l.split('\t', 1)[0]) for l in gzip.open(ev, 'rt') if 'tribunal_add_spawn:' in l})
            tk, edges = ticks(pb)
            o = offset(edges, spawns)
            if o is None or not tk:
                continue
            times = [t[0] for t in tk]
            for w in tribunal_pickup.waves(ev):
                key = ('fast' if w['delay'] < 1000 else 'slow, still on an earlier pull'
                       if w['cause'] == 'still on an earlier pull' else 'slow, other cause')
                a, z = w['t0'] + o, w['t0'] + o + max(w['delay'], 1000)
                win = tk[bisect.bisect_left(times, a):bisect.bisect_right(times, z)]
                rows[key].append((w, win))
    for key in ('fast', 'slow, still on an earlier pull', 'slow, other cause'):
        ws = rows[key]
        if not ws:
            continue
        n = [len(win) for _, win in ws]
        gaps = [b[0] - a[0] for _, win in ws for a, b in zip(win, win[1:])]
        assist = [t[1] for _, win in ws for t in win if t[1]]
        acts = collections.Counter(a for _, win in ws for a in {x for t in win for x in t[2]})
        first = collections.Counter(t[2][0] if t[2] else '(none OK)' for _, win in ws for t in win)
        print(f"\n## {key}: {len(ws)} waves, median pickup {statistics.median(w['delay'] for w, _ in ws):.0f} ms")
        print(f"- tank ticks in window: median {statistics.median(n)}, tick gap median {statistics.median(gaps) if gaps else 0:.0f} ms, "
              f"p90 {sorted(gaps)[int(.9 * len(gaps))] if gaps else 0:.0f} ms")
        if assist:
            print(f"- tank-assist trigger evaluated in {len(assist)} ticks: active {100 * sum(a[2] for a in assist) / len(assist):.0f}%, "
                  f"tank_target entry == current entry {100 * sum(a[0] == a[1] for a in assist) / len(assist):.0f}%, "
                  f"no current {100 * sum(a[0] == '0' for a in assist) / len(assist):.0f}%")
        print("- waves with the action OK in the window: " + ", ".join(f"{a} {100 * c / len(ws):.0f}%" for a, c in acts.most_common(12)))
        tot = sum(first.values())
        print("- what each tick did (first OK action): " + ", ".join(f"{a} {100 * c / tot:.0f}%" for a, c in first.most_common(10)))


if __name__ == '__main__':
    main()
