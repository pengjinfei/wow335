"""Summarize this single run; preserve frame rows and avoid inferring spell hits from geometry."""
import collections
import gzip
import json
import math
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
RUN = HERE / "brann-checkpoint"
HELPERS = runpy.run_path(str(HERE.parent / "tribunal-gaze-movement-2026-11-11/analyze.py"))
fields, low = HELPERS["fields"], HELPERS["low"]


def guid(value):
    return None if value == "none" else low(value)


def trace_frames(text):
    casts, positions = [], []
    current_cast, current_position = None, None
    for number, line in enumerate(text.splitlines(), 1):
        row = fields(line)
        if "tribunal-consecration " in line:
            row.update(line=number, enemies=[])
            casts.append(row)
            current_cast = row
        elif "tribunal-consecration-enemy " in line:
            assert current_cast and all(row[k] == current_cast[k] for k in ("app_ms", "phase", "tank"))
            current_cast["enemies"].append(dict(line=number, **row))
        elif "tribunal-handoff-position " in line:
            row.update(line=number, guards=[])
            positions.append(row)
            current_position = row
        elif "tribunal-handoff-guard " in line:
            assert current_position and all(row[k] == current_position[k] for k in ("app_ms", "stage", "bot"))
            current_position["guards"].append(dict(line=number, **row))
    return casts, positions


def position_review(positions, events, cutoff):
    positions = [p for p in positions if p["rel_ms"] <= cutoff]
    selected = [p for p in positions if p["stage"] == "selected"]
    point = lambda value: tuple(map(float, value.split(",")))
    cases = []
    for before in selected:
        for after in positions:
            if after["stage"] != "evaluate" or after["bot"] != before["bot"]:
                continue
            if not 0 < int(after["app_ms"]) - int(before["app_ms"]) <= 6000:
                continue
            if math.dist(point(after["point"]), point(before["point"])) > 1:
                continue
            initial = {guid(g["guard"]): g for g in before["guards"]}
            front = [g for g in after["guards"] if guid(g["guard"]) in initial
                     and initial[guid(g["guard"])]["point_in_front"] == "false"
                     and g["point_in_front"] == "true" and float(g["point_dist2d"]) <= 20]
            if front:
                cases.append(dict(selected_line=before["line"], later_line=after["line"],
                                  selected_rel_ms=before["rel_ms"], later_rel_ms=after["rel_ms"],
                                  bot=guid(before["bot"]), selected_point=before["point"], actual_point=after["point"],
                                  tank_before=before["tank_pos"], tank_after=after["tank_pos"],
                                  tank_shift_yd=math.dist(point(before["tank_pos"]), point(after["tank_pos"])),
                                  guards=front))
                break
    damage = [r for r in events if int(r[0]) <= cutoff and r[1] == "damage" and r[4] == "42724" and int(r[6]) > 0]
    cleave = collections.Counter()
    for row in damage:
        cleave[row[3]] += int(row[6])
    handoff = (RUN / "n1-realm1-protector-handoff.txt").read_text().splitlines()
    confirmed = [line for line in handoff if "state=confirmed" in line]
    report = dict(pre_interruption_selected=len(selected),
                  all_selected_clear_of_20yd_front=all(not any(float(g["point_dist2d"]) < 19.999
                                                              and g["point_in_front"] == "true"
                                                              for g in p["guards"]) for p in selected),
                  later_near_endpoint_front_cases=cases, cleave_damage_before_interruption=dict(cleave),
                  handoff_confirmations=len(confirmed),
                  handoff_releases=sum("state=released" in line for line in handoff),
                  limits=["Snapshots do not sample every movement frame; front flips do not prove a future failure.",
                          "The sleep interruption excludes the later strategy outcome."])
    assert report["all_selected_clear_of_20yd_front"]
    (RUN / "position-review.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    (RUN / "handoff-confirmations.txt").write_text("\n".join(confirmed) + "\n")
    (RUN / "pre-interruption-cleave-damage.tsv").write_text("\n".join("\t".join(r) for r in damage) + "\n")
    return report


def main():
    trace = (RUN / "n1-realm1-TribunalTaunt.txt").read_text()
    casts, positions = trace_frames(trace)
    rows = [line.rstrip("\n").split("\t") for line in gzip.open(RUN / "n1-realm1-events.tsv.gz", "rt")]
    assert all(len(r) == 8 for r in rows)
    offsets = collections.Counter(int(m[1]) - int(r[0]) for r in rows
                                  if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r[7])))
    offset = offsets.most_common(1)[0][0] if offsets else None
    times = sorted(set(int(r[0]) for r in rows))
    long_gaps = [dict(start_ms=a, end_ms=b, gap_ms=b-a) for a, b in zip(times, times[1:]) if b-a > 10000]
    interruption = json.loads((RUN / "environment-interruption.json").read_text())
    assert interruption["reason"] == "Clamshell Sleep" and len(long_gaps) == 1
    valid_until = long_gaps[0]["start_ms"]
    for frame in casts + positions:
        frame["rel_ms"] = int(frame["app_ms"]) - offset if offset is not None else None
    outside = [r for r in casts if r["phase"] == "useful" and r["reason"] == "target_outside_melee"]
    opportunities = []
    for frame in outside:
        assert frame["result"] == "false" and frame["target_melee"] == "false"
        nearby = [enemy for enemy in frame["enemies"] if enemy["center_within8"] == "true"
                  and enemy["valid_attack"] == "true" and guid(enemy["victim"]) not in (None, guid(frame["tank"]))]
        if nearby:
            opportunities.append(dict(frame=frame, nearby_adds_hitting_others=nearby))
    # A selected point must satisfy the same current-facing screen used by the original selector.
    for frame in positions:
        if frame["stage"] == "selected":
            assert not any(float(g["point_dist2d"]) < 19.999 and g["point_in_front"] == "true"
                           for g in frame["guards"]), frame
    kinds = collections.Counter((r["phase"], r["reason"], r["result"]) for r in casts)
    deaths = [dict(ms=int(r[0]), source=int(r[2]), target=int(r[3]), spell=int(r[4]), detail=r[7])
              for r in rows if r[1] == "death"]
    first_death = min((d["ms"] for d in deaths), default=None)
    context = dict(
        casts=[r for r in casts if first_death is not None and r["rel_ms"] is not None
               and first_death - 10000 <= r["rel_ms"] <= first_death + 1000],
        positions=[r for r in positions if first_death is not None and r["rel_ms"] is not None
                   and first_death - 10000 <= r["rel_ms"] <= first_death + 1000],
        events=[r for r in rows if first_death is not None and first_death - 10000 <= int(r[0]) <= first_death + 1000
                and (r[1] in ("damage", "spell", "death") or r[7].startswith(("resource:", "heal:", "tank_")))])
    pmon = json.loads((RUN / "n1-realm1-pmon.json").read_text())
    relevant_pmon = [dict(type=group["type"], **row) for group in pmon["metrics"] for row in group.get("rows", [])
                     if row["name"] in ("consecration", "tribunal bring protector to tank", "tribunal flee searing gaze")]
    position_result = position_review(positions, rows, valid_until)
    summary = dict(
        runs=json.loads((RUN / "n1-runs.json").read_text()), offset_histogram=dict(offsets),
        total_consecration_frames=len(casts),
        consecration_outcomes=[dict(phase=k[0], reason=k[1], result=k[2], count=v) for k, v in kinds.items()],
        outside_melee_frames=len(outside), outside_with_adds_hitting_others_within8=len(opportunities),
        outside_with_ready_cd_and_gcd=sum(r["frame"]["cd_active"] == "false" and r["frame"]["gcd_ms"] == "0"
                                        for r in opportunities),
        position_frames=len(positions), selected_frames=sum(r["stage"] == "selected" for r in positions),
        position_bots=dict(collections.Counter(guid(r["bot"]) for r in positions)), deaths=deaths,
        environment=interruption, long_event_gaps=long_gaps, valid_diagnostic_until_rel_ms=valid_until,
        pre_interruption_consecration_frames=sum(r["rel_ms"] <= valid_until for r in casts),
        pre_interruption_position_frames=sum(r["rel_ms"] <= valid_until for r in positions),
        pre_interruption_nearby_add_refusals=sum(r["frame"]["rel_ms"] <= valid_until for r in opportunities),
        pre_interruption_ready_refusals=sum(r["frame"]["rel_ms"] <= valid_until
                                            and r["frame"]["cd_active"] == "false" and r["frame"]["gcd_ms"] == "0"
                                            for r in opportunities),
        pre_interruption_near_endpoint_front_flips=len(position_result["later_near_endpoint_front_cases"]),
        actual_consecration_casts=sum(r[1] == "spell" and r[4] == "48819" and "dst=" in r[7] for r in rows),
        pmon=relevant_pmon,
        limits=["center_within8 is geometry, not a strict cast or actual hit predicate.",
                "Ready CD/GCD does not prove mana, assist, movement or spell cast checks would pass.",
                "Death events can include repeated deaths; do not substitute event count for distinct characters.",
                "Single diagnostic checkpoint does not change the fixed full-entry 4/5 result."])
    for name, data in [("consecration-frames.json.gz", casts), ("handoff-position-frames.json.gz", positions),
                       ("nearby-add-rejections.json.gz", opportunities), ("first-death-context.json.gz", context)]:
        (RUN / name).write_bytes(gzip.compress(json.dumps(data, ensure_ascii=False, indent=2).encode(), mtime=0))
    (RUN / "diagnostic-analysis.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
