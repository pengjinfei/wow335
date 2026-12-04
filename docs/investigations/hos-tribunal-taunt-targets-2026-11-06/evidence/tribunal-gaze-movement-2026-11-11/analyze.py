"""Pair same-bot action/candidate/MoveTo records without assuming OK means arrival."""

import collections
import gzip
import json
import math
import re
from pathlib import Path


BASE = Path(__file__).resolve().parent
RUN = BASE / "brann-checkpoint"
ACTION = "tribunal flee searing gaze"


def fields(line):
    matches = list(re.finditer(r"(?:^|\s)([a-zA-Z_]\w*)=", line))
    return {m[1]: line[m.end():matches[i + 1].start() if i + 1 < len(matches) else len(line)].strip().strip("'")
            for i, m in enumerate(matches)}


def low(guid):
    match = re.search(r"Low: (\d+)", guid)
    assert match, guid
    return int(match[1])


def point(text):
    return tuple(map(float, text.split(",")))


def distance(a, b):
    return math.dist(point(a)[:2], point(b)[:2])


def analyze(trace, ticks):
    active, actions, priest_moves = {}, [], []
    pending = {}
    for number, line in enumerate(trace.splitlines(), 1):
        if not any(s in line for s in ["tribunal-gaze-action ", "tribunal-move-away ", "tribunal-move "]):
            continue
        row = fields(line)
        row.update(line=number, guid_low=low(row["guid"]))
        guid = row["guid_low"]
        if "tribunal-gaze-action " in line:
            if row["result"] == "begin":
                assert guid not in active, row
                active[guid] = dict(begin=row, candidates=[])
            elif row["result"] == "end":
                action = active.pop(guid)
                action["end"] = row
                assert action["candidates"], action
                assert all("move_result" in c for c in action["candidates"]), action
                actions.append(action)
        elif "tribunal-move-away " in line:
            if row["action"] == ACTION:
                action = active[guid]
                assert int(row["candidate"]) == len(action["candidates"]), row
                action["candidates"].append(dict(candidate=row))
        elif "tribunal-move " in line:
            if row["result"] == "begin":
                assert guid not in pending, row
                pending[guid] = row
                if row["action"] == ACTION:
                    active[guid]["candidates"][-1]["move_begin"] = row
            else:
                begin = pending.pop(guid)
                assert begin["action"] == row["action"], row
                move = dict(begin=begin, result=row)
                if guid == 1147:
                    priest_moves.append(move)
                if row["action"] == ACTION:
                    candidate = active[guid]["candidates"][-1]
                    assert "move_begin" in candidate and "move_result" not in candidate
                    candidate["move_result"] = row
                    center = candidate["candidate"]["target_pos"]
                    candidate["submitted_center_distance_2d"] = round(distance(row["destination"], center), 3)
                    candidate["new_active_spline"] = (row["spline"] != begin["spline"] and
                                                       row["spline_finalized"] == "false")
                    if candidate["new_active_spline"]:
                        candidate["spline_end_center_distance_2d"] = round(distance(row["spline_end"], center), 3)
    tick_rows = [fields(l) for l in ticks.splitlines() if "tribunal-gaze-tick " in l]
    for row in tick_rows:
        row["target_low"] = low(row["target"])
        for key in ["app_ms", "spline", "spline_initialized", "spline_finalized", "spline_end", "channel",
                    "channel_left_ms", "cast_blocks_move"]:
            assert key in row, (key, row)
    assert not active and not pending, (active, pending)
    priest = [a for a in actions if a["begin"]["guid_low"] == 1147]
    candidates = [c for a in priest for c in a["candidates"]]
    summary = dict(
        actions_by_bot=dict(collections.Counter(a["begin"]["bot"] for a in actions)),
        priest_actions=len(priest), priest_move_candidates=len(candidates),
        priest_candidate_results=dict(collections.Counter(c["move_result"]["result"] for c in candidates)),
        priest_channel_accepted=[c for c in candidates if c["move_result"]["result"].startswith("accepted_") and
                                 c["move_result"]["channel"] != "0"],
        priest_new_spline_short_end=[c for c in candidates if c["new_active_spline"] and
                                    c["spline_end_center_distance_2d"] < 11.9],
        priest_damage_ticks=sum(r["target_low"] == 1147 for r in tick_rows),
        priest_blocked_damage_ticks=sum(r["target_low"] == 1147 and r["cast_blocks_move"] == "true"
                                       for r in tick_rows))
    return summary, actions, tick_rows, priest_moves


def main():
    trace = (RUN / "n1-realm1-TribunalTaunt.txt").read_text()
    ticks = (RUN / "n1-realm1-TribunalGaze.txt").read_text()
    summary, actions, ticks, moves = analyze(trace, ticks)
    events = [line.rstrip("\n").split("\t", 7) for line in
              gzip.open(RUN / "n1-realm1-events.tsv.gz", "rt")]
    offsets = collections.Counter(int(m[1]) - int(r[0]) for r in events
                                  if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r[7])))
    offset = offsets.most_common(1)[0][0]
    summary["app_ms_minus_rel_ms"] = dict(offsets)
    summary["priest_tick_positive"] = sum(int(r["damage"]) > 0 for r in ticks if r["target_low"] == 1147)
    summary["priest_tick_damage"] = sum(int(r["damage"]) for r in ticks if r["target_low"] == 1147)
    summary["priest_action_results"] = dict(collections.Counter(
        a["end"]["moved"] for a in actions if a["begin"]["guid_low"] == 1147))
    summary["priest_tick_by_gaze"] = {}
    for gaze in sorted(set(low(r["gaze"]) for r in ticks if r["target_low"] == 1147)):
        group = [r for r in ticks if r["target_low"] == 1147 and low(r["gaze"]) == gaze]
        summary["priest_tick_by_gaze"][gaze] = dict(
            ticks=len(group), positive_ticks=sum(int(r["damage"]) > 0 for r in group),
            damage=sum(int(r["damage"]) for r in group))
    terminal = (RUN / "n1-realm1-terminal.tsv").read_text().strip().split("\t")
    deaths = [r for r in events if r[1] == "death"]
    summary["terminal"] = dict(run=int(terminal[0]), attempt=int(terminal[2]), result=terminal[3],
                               duration_ms=int(terminal[4]), distinct_deaths=int(terminal[5]),
                               death_events=len(deaths), first_death_rel_ms=int(deaths[0][0]))
    assert len(set(r[2] for r in deaths)) == summary["terminal"]["distinct_deaths"]
    native = [r for r in events if r[1] == "damage" and r[3] == "1147" and r[5] == "28265"]
    assert len(native) == summary["priest_damage_ticks"]
    assert sum(int(r[6]) for r in native) == summary["priest_tick_damage"]
    for tick in ticks:
        assert any(r[1] == "damage" and int(r[2]) == low(tick["gaze"]) and
                   int(r[3]) == tick["target_low"] and r[6] == tick["damage"] and
                   (m := re.search(r"gaze_tick:ms=(\d+)", r[7])) and
                   abs(int(m[1]) - int(tick["app_ms"])) <= 2 for r in events), tick
    columns = ["rel_ms", "app_ms", "candidate", "result", "raw", "corrected", "destination", "last_issuer",
               "wait_remaining_ms", "channel", "channel_left_ms", "cast_blocks_move", "spline",
               "spline_finalized", "spline_end", "spline_end_center_distance_2d"]
    table = []
    for action in actions:
        if action["begin"]["guid_low"] != 1147:
            continue
        for candidate in action["candidates"]:
            row = dict(candidate["move_result"])
            row.update(candidate["candidate"])
            row["result"] = candidate["move_result"]["result"]
            row["rel_ms"] = int(row["app_ms"]) - offset
            row["spline_end_center_distance_2d"] = candidate.get("spline_end_center_distance_2d", "unlaunched")
            table.append("\t".join(str(row.get(c, "")) for c in columns))
    (RUN / "priest-candidates.tsv").write_text("\t".join(columns) + "\n" + "\n".join(table) + "\n")
    priest_events = [r for r in events if r[2] == "1147" or r[3] == "1147"]
    (RUN / "priest-events.tsv.gz").write_bytes(gzip.compress(
        "".join("\t".join(r) + "\n" for r in priest_events).encode(), mtime=0))
    (RUN / "gaze-analysis.json").write_text(json.dumps(summary, indent=2) + "\n")
    for name, rows in [("gaze-actions", actions), ("gaze-ticks", ticks), ("priest-moves", moves)]:
        (RUN / (name + ".json.gz")).write_bytes(gzip.compress(json.dumps(rows, indent=2).encode(), mtime=0))
    print(json.dumps({k: v if not isinstance(v, list) else len(v) for k, v in summary.items()}))


if __name__ == "__main__":
    main()
