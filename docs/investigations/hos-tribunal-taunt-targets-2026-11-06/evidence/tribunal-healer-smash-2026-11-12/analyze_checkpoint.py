"""Audit the archived single checkpoint; move acceptance, arrival and healing remain separate facts."""

import collections
import gzip
import hashlib
import json
import math
import re
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE / "brann-checkpoint"
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
HELPERS = runpy.run_path(str(HERE.parent / "tribunal-gaze-movement-2026-11-11/analyze.py"))
fields, low, point = (HELPERS[k] for k in ("fields", "low", "point"))


def main():
    events = [line.rstrip("\n").split("\t", 7) for line in gzip.open(RUN / "events.tsv.gz", "rt")]
    assert events and all(len(row) == 8 for row in events)
    assert all(int(a[0]) <= int(b[0]) for a, b in zip(events, events[1:], strict=False))
    offsets = collections.Counter(int(match[1]) - int(row[0]) for row in events
                                  if (match := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", row[7])))
    offset = offsets.most_common(1)[0][0] if offsets else None
    moves, candidates, choices = [], [], []
    issued = []
    candidate_reasons = collections.Counter()
    current = None
    for number, line in enumerate(gzip.open(RUN / "TribunalTaunt.txt.gz", "rt"), 1):
        if not any(tag in line for tag in ("tribunal-healer-", "tribunal-gaze-choice ",
                                          "tribunal-gaze-rejection ", "tribunal-move ")):
            continue
        row = dict(fields(line), line=number)
        if "tribunal-healer-move " in line:
            current = {**row, "guid": low(row["bot"]), "app_ms": int(row["app_ms"]),
                       "sources": [], "anchors": []}
            moves.append(current)
            if row["moved"] == "true":
                issued.append((current["app_ms"], current["guid"], row["spline"]))
        elif "tribunal-healer-smash-source " in line:
            assert current is not None and low(row["bot"]) == current["guid"]
            current["sources"].append(row)
        elif "tribunal-healer-anchor " in line:
            assert current is not None and low(row["bot"]) == current["guid"]
            current["anchors"].append(row)
        elif "tribunal-healer-candidate " in line:
            candidates.append(row)
            candidate_reasons[row["reason"]] += 1
        elif "tribunal-gaze-choice " in line:
            choices.append(row)
        elif "tribunal-gaze-rejection " in line:
            candidate_reasons["gaze:" + row["reason"]] += 1
        elif "tribunal-move " in line and row["result"].startswith("accepted_"):
            issued.append((int(row["app_ms"]), low(row["guid"]), row["spline"]))

    poses = {}
    alive = {}
    for row in events:
        key = int(row[0]), int(row[2])
        if row[7].startswith("pos:"):
            poses[key] = point(row[7][4:])
        elif row[7].startswith("resource:"):
            alive[key] = "alive=true" in row[7]
    started = [row for row in moves if row["moved"] == "true" and row["reason"] == "started"]
    ordinary = [row for row in started if row["action"] in ("flee", "reach party member to heal")]
    for row in started:
        row["rel_ms"] = row["app_ms"] - offset if offset is not None else None
        row["arrival"] = None
        row["effective_heal_after_arrival"] = 0
        row["effective_tank_heal_after_arrival"] = 0
        end = point(row["spline_end"])
        assert len(end) == 3 and all(math.isfinite(v) for v in end)
        if row["rel_ms"] is not None:
            next_issue = min((app_ms for app_ms, guid, spline in issued
                              if guid == row["guid"] and app_ms > row["app_ms"] and spline != row["spline"]),
                             default=row["app_ms"] + 6000)
            observation_end = min(row["rel_ms"] + 6000, next_issue - offset)
            row["arrival_observation_end_ms"] = observation_end
            samples = [(ms, math.dist(pos, end)) for (ms, guid), pos in poses.items()
                       if guid == row["guid"] and row["rel_ms"] <= ms < observation_end
                       and alive.get((ms, guid), False)]
            row["arrival"] = next(({"ms": ms, "distance": distance} for ms, distance in sorted(samples)
                                   if distance <= 1.0), None)
            if row["arrival"]:
                row["effective_heal_after_arrival"] = sum(int(e[6]) for e in events
                                                         if e[2] == str(row["guid"])
                                                         and e[7].startswith("heal:") and int(e[6]) > 0
                                                         and row["arrival"]["ms"] <= int(e[0])
                                                         <= row["arrival"]["ms"] + 6000)
                if row["tank"] != "none":
                    tank = str(low(row["tank"]))
                    row["effective_tank_heal_after_arrival"] = sum(
                        int(e[6]) for e in events if e[2] == str(row["guid"]) and e[3] == tank
                        and e[7].startswith("heal:") and int(e[6]) > 0
                        and row["arrival"]["ms"] <= int(e[0]) <= row["arrival"]["ms"] + 6000)
        if row in ordinary:
            distances = [float(source["spline_end_distance2d"]) for source in row["sources"]]
            row["minimum_endpoint_smash_distance"] = min(distances, default=None)
            # TRACE rounds distance/coordinates to 0.001yd; never treat it as unrounded geometry.
            assert not distances or min(distances) >= 13.995, row
            row["matching_candidate_logs"] = [c for c in candidates
                                              if low(c["bot"]) == row["guid"] and c["reason"] == "valid"
                                              and 0 <= row["app_ms"] - int(c["app_ms"]) <= 100
                                              and math.dist(point(c["end"]), end) <= 0.01]

    audit = runpy.run_path(str(ROOT / "scripts/audit_roster_snapshots.py"))["audit"]
    roster = [audit(p) for p in sorted((RUN / "rosters").glob("*.tsv"))]
    previous = json.loads((HERE.parent / "tribunal-consecration-self-2026-11-12/brann-checkpoint/"
                           "roster-audit.json").read_text())["snapshots"]
    expected = {row["spec"]: row["fingerprint"] for row in previous}
    assert len(roster) == 5 and not any(row["errors"] for row in roster)
    assert {row["spec"]: row["fingerprint"] for row in roster} == expected
    cheats = []
    for row in roster:
        values = dict(line.split("\t") for line in Path(row["file"]).read_text().splitlines()
                      if line.count("\t") == 1)
        cheats.append(values["effective_cheats"])
    assert cheats == ["0"] * 5
    (RUN / "roster-audit.json").write_text(json.dumps({"snapshots": roster, "match_run2505": True,
                                                      "effective_cheats": cheats}, indent=2) + "\n")

    terminal = (RUN / "terminal.tsv").read_text().rstrip("\n").split("\t", 6)
    deaths = [row for row in events if row[1] == "death"]
    healers = [row for row in moves if row["healer"] == "true"]
    result = {"run": int(terminal[0]), "attempt": int(terminal[2]), "result": terminal[3],
              "duration_ms": int(terminal[4]), "distinct_deaths": int(terminal[5]), "notes": terminal[6],
              "death_events": len(deaths), "first_death": deaths[0] if deaths else None,
              "app_ms_minus_rel_ms": dict(offsets), "selected_clock_offset": offset,
              "healer_outcomes": dict(collections.Counter(row["action"] + ":" + row["reason"] for row in healers)),
              "ordinary_started": len(ordinary),
              "ordinary_arrivals_within_6s": sum(row["arrival"] is not None for row in ordinary),
              "ordinary_arrival_followed_by_heal": sum(row["effective_heal_after_arrival"] > 0 for row in ordinary),
              "ordinary_arrival_followed_by_tank_heal": sum(row["effective_tank_heal_after_arrival"] > 0
                                                           for row in ordinary),
              "ordinary_with_source_snapshots": sum(bool(row["sources"]) for row in ordinary),
              "minimum_ordinary_endpoint_smash_distance": min(
                  (row["minimum_endpoint_smash_distance"] for row in ordinary
                   if row["minimum_endpoint_smash_distance"] is not None), default=None),
              "gaze_choice_tiers": dict(collections.Counter(row["tier"] for row in choices
                                                             if row["healer_preference"] == "true")),
              "gaze_arrivals_within_6s": sum(row["arrival"] is not None for row in started
                                             if row["action"] == "tribunal flee searing gaze"),
              "candidate_reasons_sampled": dict(candidate_reasons),
              "healer_blocked_with_smash_aura": [row for row in healers if row["reason"] == "movement_blocked"
                                                  and row["smash_aura"] == "true"],
              "max_native_event_gap_ms": max(int(b[0]) - int(a[0]) for a, b in zip(events, events[1:], strict=False)),
              "uncovered_or_limited": ["Candidate TRACE is throttled; missing logs do not mean no candidate.",
                                       "A missing living pose sample does not prove no arrival.",
                                       "Post-arrival healing is temporal coverage, not proof of net survival benefit.",
                                       "Initial safety does not cover a new gaze, chase or a later re-navigation."]}
    assert len({row[2] for row in deaths}) == result["distinct_deaths"]
    (RUN / "analysis.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    with gzip.open(RUN / "movement-analysis.json.gz", "wt") as stream:
        json.dump({"moves": moves, "choices": choices, "candidates": candidates}, stream, ensure_ascii=False)
    paths = [RUN / "events.tsv.gz", RUN / "TribunalTaunt.txt.gz", RUN / "terminal.tsv", Path(__file__)]
    inputs = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (RUN / "analysis-inputs.json").write_text(json.dumps(inputs, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ("healer_blocked_with_smash_aura", "uncovered_or_limited")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
