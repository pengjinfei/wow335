"""Tribunal waves: what the tank was doing between a wave's first contact and the tank's first hit on it.

Per wave (oracles pulls labelled summoned 1665), over the tank_state / tank_actions samples (1 Hz) in
[first contact, tank's first hit] (or the first 1 s for a fast wave): non-combat engine, still on a creature of an earlier
pull, moving, not in melee, distance to the wave at contact, and the actions it executed. Slow (pickup >= 1 s) vs fast.
Run from the repo root: tribunal_pickup.py <batch dir>..."""
import collections
import gzip
import math
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, 'tools/runlab')
import oracles, segments  # noqa: E401,E402

_, BY_ENTRY, _ = segments.load_route('azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/599-halls-of-stone.route')
STATE = re.compile(r"engine=(\d) combat=\w+ alive=(\w+) hp=\d+ victim=(\d+) melee=(\w+) select=\d+ moving=(\w+)")
POS = re.compile(r"pos=?:?(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)")
OK = re.compile(r"A:([^|]+?) - OK")


def waves(events):
    o = oracles.scan(events)
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events, "rt")]
    tank = o["tank"]
    states, actions, tpos, spawn_pos, owner = [], collections.defaultdict(list), [], {}, {}
    for i, p in enumerate(o["pulls"]):
        for e in p["enemies"]:
            owner[e] = i
    for r in rows:
        if len(r) < 8 or r[1] != "state":
            continue
        t, text = int(r[0]), r[7]
        if r[2] == tank and text.startswith("tank_state:"):
            m = STATE.search(text)
            if m:
                states.append((t, m[1] == "1", m[2] == "true", m[3], m[4] == "true", m[5] == "true"))
        elif r[2] == tank and text.startswith("tank_actions:"):
            actions[t] += OK.findall(text)
        elif r[2] == tank and text.startswith("pos:"):
            tpos.append((t, tuple(map(float, text[4:].split(",")))))
        elif text.startswith("tribunal_add_spawn:"):
            m = POS.search(text)
            spawn_pos[r[2]] = tuple(map(float, m.groups()))
    for i, p in enumerate(o["pulls"]):
        if 'summoned 1665' not in {BY_ENTRY.get(o['spawn'].get(e, ('', ''))[1]) for e in p['enemies']}:
            continue
        if p["tank_first"] is None:
            continue
        delay = p["tank_first"] - p["t"]
        end = p["tank_first"] if delay >= 1000 else p["t"] + 1000
        window = [s for s in states if p["t"] <= s[0] <= end] or [max((s for s in states if s[0] <= p["t"]), default=None)]
        window = [s for s in window if s]
        if not window or not any(s[2] for s in window):
            continue
        acts = collections.Counter(a for t, a_list in actions.items() if p["t"] <= t <= end for a in a_list)
        here = max(((t, pt) for t, pt in tpos if t <= p["t"]), default=(0, None))[1]
        spots = [spawn_pos[e] for e in p["enemies"] if e in spawn_pos]
        dist = min(math.dist(here, s) for s in spots) if here and spots else None
        busy = any(s[3] != "0" and owner.get(s[3], i) < i for s in window)  # still on a creature of an earlier pull
        cause = ("non-combat engine at contact" if window[0][1] else
                 "fleeing Searing Gaze" if acts.get("tribunal flee searing gaze") else
                 "still on an earlier pull" if busy else
                 "walking to it (not in melee)" if any(not s[4] for s in window) else "other")
        yield dict(cause=cause, delay=delay, t0=p["t"], n=len(window), nc=sum(s[1] for s in window) / len(window), busy=busy,
                   moving=sum(s[5] for s in window) / len(window), nomelee=sum(not s[4] for s in window) / len(window),
                   novictim=sum(s[3] == "0" for s in window) / len(window), dist=dist, acts=acts,
                   first_engine=window[0][1])


CAUSES = ("non-combat engine at contact", "fleeing Searing Gaze", "still on an earlier pull", "walking to it (not in melee)",
          "other")


def main():
    out = collections.defaultdict(list)
    for b in sys.argv[1:]:
        for ev in sorted(Path(b).glob('realm*/events.tsv.gz')):
            for w in waves(ev):
                key = 'fast (<1 s)' if w['delay'] < 1000 else 'slow 1-3 s' if w['delay'] < 3000 else 'slow >=3 s'
                out[key].append(w)
    print("| tank pickup | waves | non-combat engine at contact | samples in non-combat engine | still on an earlier pull | "
          "moving | not in melee | no victim | median distance to the wave at contact |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for key in ('fast (<1 s)', 'slow 1-3 s', 'slow >=3 s'):
        ws = out[key]
        d = [w['dist'] for w in ws if w['dist'] is not None]
        m = lambda f: f"{100 * statistics.mean(w[f] for w in ws):.0f}%"  # noqa: E731
        print(f"| {key} | {len(ws)} | {100 * sum(w['first_engine'] for w in ws) / len(ws):.0f}% | {m('nc')} | "
              f"{100 * sum(w['busy'] for w in ws) / len(ws):.0f}% | {m('moving')} | {m('nomelee')} | {m('novictim')} | "
              f"{statistics.median(d) if d else 0:.1f} |")
    print("\n| tank pickup | " + " | ".join(CAUSES) + " |\n|---|" + "---:|" * len(CAUSES))
    for key in ('fast (<1 s)', 'slow 1-3 s', 'slow >=3 s'):
        c = collections.Counter(w['cause'] for w in out[key])
        print(f"| {key} | " + " | ".join(f"{c[k]} ({100 * c[k] / len(out[key]):.0f}%)" for k in CAUSES) + " |")
    for key in ('fast (<1 s)', 'slow 1-3 s', 'slow >=3 s'):
        acts = collections.Counter()
        for w in out[key]:
            acts.update(set(w['acts']))
        print(f"\n{key}: actions executed in the window (share of waves): " +
              ", ".join(f"{a} {100 * n / len(out[key]):.0f}%" for a, n in acts.most_common(14)))


if __name__ == "__main__":
    main()
