"""Join final local range decisions to native casts, damage and observed guard victims."""
import collections
import gzip
import json
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
RUN = HERE / "brann-checkpoint"
HELPERS = runpy.run_path(str(HERE.parent / "tribunal-gaze-movement-2026-11-11/analyze.py"))
fields = HELPERS["fields"]


def guid(value):
    if value == "none":
        return None
    return int(value) if value.isdigit() else HELPERS["low"](value)


def parse(text):
    general, ranges, victims = [], [], []
    current = None
    for line_number, line in enumerate(text.splitlines(), 1):
        row = fields(line)
        if "tribunal-consecration " in line:
            row.update(line=line_number, enemies=[])
            general.append(row)
            current = row
        elif "tribunal-consecration-enemy " in line:
            assert current and all(current[k] == row[k] for k in ("app_ms", "phase", "tank"))
            current["enemies"].append(dict(line=line_number, **row))
            victims.append(dict(app_ms=int(row["app_ms"]), guard=guid(row["enemy"]), victim=guid(row["victim"])))
        elif "tribunal-consecration-range " in line:
            assert current and current["phase"] == "useful" and current["reason"] == "passed"
            assert guid(current["tank"]) == guid(row["paladin"])
            assert 0 <= int(row["app_ms"]) - int(current["app_ms"]) <= 1000
            assert row["target_value"].strip('"') == "self target"
            row.update(line=line_number, parent=current)
            ranges.append(row)
        elif "tribunal-taunt-candidate " in line:
            victims.append(dict(app_ms=int(row["app_ms"]), guard=guid(row["guard"]), victim=guid(row["victim"])))
    return general, ranges, victims


def main():
    general, ranges, victims = parse((RUN / "n1-realm1-TribunalTaunt.txt").read_text())
    rows = [line.rstrip("\n").split("\t") for line in gzip.open(RUN / "n1-realm1-events.tsv.gz", "rt")]
    assert all(len(r) == 8 for r in rows)
    events = [dict(ms=int(r[0]), kind=r[1], source=int(r[2]), target=int(r[3]), spell=int(r[4]),
                   entry=int(r[5]), value=int(r[6]), detail=r[7])
              for r in rows]
    offsets = collections.Counter(int(m[1]) - r["ms"] for r in events
                                  if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r["detail"])))
    offset = offsets.most_common(1)[0][0] if offsets else None
    assert offset is not None, "No synchronized gaze clock; manual alignment required"
    for r in general + ranges:
        r["rel_ms"] = int(r["app_ms"]) - offset
    for r in victims:
        r["rel_ms"] = r["app_ms"] - offset
    native_casts = [r for r in events if r["kind"] == "spell" and r["source"] == 1146
                    and r["spell"] == 48819 and "dst=" in r["detail"]]
    joined = []
    for cast in native_casts:
        candidates = [r for r in ranges if r["useful"] == "true" and -3 <= cast["ms"] - r["rel_ms"] <= 200]
        if not candidates:
            joined.append(dict(cast=cast, range=None, old_melee_gate_reject=None, handoffs=[]))
            continue
        frame = min(candidates, key=lambda r: abs(r["rel_ms"] - cast["ms"]))
        current_id = guid(frame["current"])
        previous_target = next((e for e in frame["parent"]["enemies"] if guid(e["enemy"]) == current_id), None)
        old_reject = (True if current_id is None else previous_target["tank_melee"] == "false"
                      if previous_target is not None else None)
        nearby = [e for e in frame["parent"]["enemies"] if e["entry"] == "27983"
                  and e["center_within8"] == "true" and guid(e["victim"]) not in (None, 1146)]
        handoffs = []
        for enemy in nearby:
            guard = guid(enemy["enemy"])
            damage = next((r for r in events if r["kind"] == "damage" and r["source"] == 1146
                           and r["target"] == guard and r["spell"] == 48819 and r["value"] > 0
                           and cast["ms"] <= r["ms"] <= cast["ms"] + 2500), None)
            on_tank = next((r for r in sorted(victims, key=lambda r: r["rel_ms"]) if damage
                            and r["guard"] == guard and r["victim"] == 1146
                            and damage["ms"] <= r["rel_ms"] <= cast["ms"] + 6000), None)
            melee = next((r for r in events if damage and r["kind"] == "damage" and r["source"] == guard
                          and r["spell"] == 0 and r["value"] > 0 and damage["ms"] <= r["ms"] <= cast["ms"] + 8000), None)
            taunts = [r for r in events if r["kind"] == "spell" and r["source"] == 1146 and r["target"] == guard
                      and r["spell"] in (31790, 62124) and cast["ms"] - 1000 <= r["ms"] <= cast["ms"] + 6000]
            other_damage = [r for r in events if r["kind"] == "damage" and r["source"] == 1146
                            and r["target"] == guard and r["spell"] != 48819 and r["value"] > 0
                            and cast["ms"] <= r["ms"] <= (on_tank["rel_ms"] if on_tank else cast["ms"] + 6000)]
            handoffs.append(dict(guard=guard, initial_victim=guid(enemy["victim"]), damage=damage,
                                 first_observed_on_tank_after_damage=on_tank, next_positive_melee=melee,
                                 nearby_taunts=taunts, other_tank_damage_before_observed_handoff=other_damage))
        joined.append(dict(cast=cast, range=frame, previous_current_snapshot=previous_target,
                           old_melee_gate_reject=old_reject, handoffs=handoffs))
    times = sorted(set(r["ms"] for r in events))
    gaps = [dict(start_ms=a, end_ms=b, gap_ms=b-a) for a, b in zip(times, times[1:]) if b-a > 10000]
    newly_cast = [r for r in joined if r["old_melee_gate_reject"]]
    assert len(joined) == len(native_casts)
    all_self = all(r["range"] is not None and guid(r["range"]["parent"]["target"]) == 1146
                   and r["range"]["target_value"].strip('"') == "self target" for r in joined)
    summary = dict(runs=json.loads((RUN / "n1-runs.json").read_text()), offset_histogram=dict(offsets),
                   native_consecration_casts=len(native_casts), joined_casts=sum(r["range"] is not None for r in joined),
                   all_casts_linked_to_self_target=all_self,
                   actual_casts_with_no_current_target=sum(r["range"] is not None
                                                          and guid(r["range"]["current"]) is None for r in joined),
                   actual_casts_with_old_melee_gate_reject=len(newly_cast),
                   newly_allowed_casts_with_guards_hitting_teammates=sum(bool(r["handoffs"]) for r in newly_cast),
                   damaged_guards_in_newly_allowed_cast_windows=sum(h["damage"] is not None for r in newly_cast for h in r["handoffs"]),
                   observed_on_tank_after_damage=sum(h["first_observed_on_tank_after_damage"] is not None
                                                    for r in newly_cast for h in r["handoffs"]),
                   local_range_outcomes=dict(collections.Counter(r["useful"] for r in ranges)),
                   deaths=[r for r in events if r["kind"] == "death"], long_event_gaps=gaps,
                   limits=["Window counts can include the same guard more than once; they are not distinct captures.",
                           "Observed damage followed by tank target does not by itself prove Consecration caused aggro.",
                           "Nearby taunts and other tank damage are retained as competing explanations.",
                           "center_within8 is geometry, not the core's exact target-selection predicate."])
    for name, value in [("cast-windows.json.gz", joined), ("range-frames.json.gz", ranges)]:
        (RUN / name).write_bytes(gzip.compress(json.dumps(value, ensure_ascii=False, indent=2).encode(), mtime=0))
    (RUN / "consecration-analysis.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
