"""Audit selected gaze routes against dispatched splines, poses and native damage."""

import collections
import gzip
import json
import math
import re
import runpy
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUN = HERE / "brann-checkpoint"
HELPERS = runpy.run_path(str(HERE.parent / "tribunal-gaze-movement-2026-11-11/analyze.py"))
fields, low, point = (HELPERS[k] for k in ("fields", "low", "point"))


def parse(trace, strict=True):
    active, actions = {}, []
    for number, line in enumerate(trace.splitlines(), 1):
        if "tribunal-gaze-action " not in line and "tribunal-gaze-route " not in line:
            continue
        row = fields(line)
        row.update(line=number, guid_low=low(row["guid"]))
        guid = row["guid_low"]
        if "tribunal-gaze-route " in line:
            assert guid in active, row
            active[guid]["routes"].append(row)
        elif row["result"] == "begin":
            assert guid not in active, row
            active[guid] = dict(begin=row, routes=[])
        elif row["result"] == "end":
            action = active.pop(guid)
            action["end"] = row
            assert row["started_ms"] == action["begin"]["app_ms"]
            if row["reason"] == "started":
                assert row["moved"] == "true" and row["spline_finalized"] == "false", row
                matches = [r for r in action["routes"] if r["collision_free"] == "true" and
                           math.dist(point(r["end"]), point(row["spline_end"])) <= 0.1]
                assert matches, action
                action["selected"] = matches[-1]
                assert float(action["selected"]["gaze_distance"]) >= 5.995, action
            else:
                assert row["moved"] == "false", row
            actions.append(action)
    if strict:
        assert not active, active
    return actions


def brief(actions):
    result = {}
    for guid in sorted(set(a["begin"]["guid_low"] for a in actions)):
        group = [a for a in actions if a["begin"]["guid_low"] == guid]
        started = [a for a in group if "selected" in a]
        result[guid] = dict(
            actions=len(group), outcomes=dict(collections.Counter(a["end"]["reason"] for a in group)),
            started=len(started), non_radial=sum(int(a["selected"]["candidate"]) != 0 for a in started),
            lateral=sum(int(a["selected"]["candidate"]) >= 7 for a in started),
            beyond_90_degrees=sum(int(a["selected"]["candidate"]) >= 9 for a in started))
    return result


def main():
    actions = parse((RUN / "n1-realm1-TribunalTaunt.txt").read_text())
    events = [l.rstrip("\n").split("\t", 7) for l in gzip.open(RUN / "n1-realm1-events.tsv.gz", "rt")]
    offsets = collections.Counter(int(m[1]) - int(r[0]) for r in events
                                  if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r[7])))
    offset = offsets.most_common(1)[0][0] if offsets else None
    spawns = {}
    poses, alive = {}, {}
    for r in events:
        if m := re.search(r"gaze_spawn:ms=(\d+) trigger_pos=([\d.,-]+)", r[7]):
            spawns[int(r[2])] = dict(ms=int(r[0]), pos=point(m[2]))
        if r[7].startswith("pos:"):
            poses[int(r[0]), int(r[2])] = point(r[7][4:])
        if r[7].startswith("resource:"):
            alive[int(r[0]), int(r[2])] = "alive=true" in r[7]
    started = [a for a in actions if "selected" in a]
    damage_after_arrival = set()
    for a in started:
        assert offset is not None
        a["rel_ms"] = int(a["end"]["app_ms"]) - offset
        end = point(a["end"]["spline_end"])
        gaze = low(a["begin"]["gaze"])
        assert gaze in spawns, a
        a["actual_center_distance_2d"] = math.dist(end[:2], spawns[gaze]["pos"][:2])
        assert a["actual_center_distance_2d"] >= 5.995, a
        a["spawn_window_clearances"] = {
            guid: math.dist(end[:2], spawn["pos"][:2]) for guid, spawn in spawns.items()
            if spawn["ms"] <= a["rel_ms"] <= spawn["ms"] + 10000 and abs(end[2] - spawn["pos"][2]) <= 6.0}
        samples = [(ms, math.dist(pos, end)) for (ms, guid), pos in poses.items()
                   if guid == a["begin"]["guid_low"] and a["rel_ms"] <= ms <= a["rel_ms"] + 6000 and
                   alive.get((ms, guid), False)]
        a["arrival"] = next((dict(ms=ms, distance=d) for ms, d in sorted(samples) if d <= 1.0), None)
        if a["arrival"]:
            damage = [i for i, r in enumerate(events) if r[1] == "damage" and int(r[2]) == gaze and
                      int(r[3]) == a["begin"]["guid_low"] and int(r[0]) >= a["arrival"]["ms"]]
            damage_after_arrival.update(damage)
            a["same_gaze_damage_after_arrival"] = sum(int(events[i][6]) for i in damage)
    gaze_damage = collections.Counter()
    for r in events:
        if r[1] == "damage" and r[5] == "28265":
            gaze_damage[int(r[3])] += int(r[6])
    summary = dict(by_guid=brief(actions), app_ms_minus_rel_ms=dict(offsets), started=len(started),
                   arrival_within_6s=sum(a["arrival"] is not None for a in started),
                   arrival_max_delay_ms=max((a["arrival"]["ms"] - a["rel_ms"] for a in started if a["arrival"]),
                                            default=None),
                   selected_candidates=dict(collections.Counter(a["selected"]["candidate"] for a in started)),
                   actual_endpoint_min_clearance=min((a["actual_center_distance_2d"] for a in started), default=None),
                   spawn_window_endpoint_min_clearance=min(
                       (d for a in started for d in a["spawn_window_clearances"].values()), default=None),
                   gaze_damage_by_guid=dict(gaze_damage),
                   same_gaze_damage_after_arrival=sum(int(events[i][6]) for i in damage_after_arrival))
    terminal = (RUN / "n1-realm1-terminal.tsv").read_text().strip().split("\t")
    deaths = [r for r in events if r[1] == "death"]
    summary["terminal"] = dict(run=int(terminal[0]), attempt=int(terminal[2]), result=terminal[3],
                               duration_ms=int(terminal[4]), distinct_deaths=int(terminal[5]), death_events=len(deaths),
                               first_death_rel_ms=int(deaths[0][0]) if deaths else None,
                               first_dead_guid=int(deaths[0][2]) if deaths else None)
    assert len(set(r[2] for r in deaths)) == int(terminal[5])
    (RUN / "analysis.json").write_text(json.dumps(summary, indent=2) + "\n")
    (RUN / "gaze-actions.json.gz").write_bytes(gzip.compress(json.dumps(actions, indent=2).encode(), mtime=0))
    columns = ["rel_ms", "guid", "candidate", "request", "selected_end", "actual_end", "clearance", "arrival_ms",
               "same_gaze_damage_after_arrival"]
    rows = [[a["rel_ms"], a["begin"]["guid_low"], a["selected"]["candidate"], a["selected"]["request"],
             a["selected"]["end"], a["end"]["spline_end"], round(a["actual_center_distance_2d"], 3),
             a["arrival"]["ms"] if a["arrival"] else "unobserved", a.get("same_gaze_damage_after_arrival", "")]
            for a in started]
    (RUN / "dispatches.tsv").write_text("\t".join(columns) + "\n" +
                                       "".join("\t".join(map(str, r)) + "\n" for r in rows))
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
