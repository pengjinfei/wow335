"""Reproduce the run2501 priest review from archived, read-only inputs."""

import bisect
import gzip
import json
import math
import re
from pathlib import Path


BASE = Path(__file__).resolve().parent / "brann-checkpoint"
OUT = BASE / "healer-gaze-review"


def main():
    rows = [line.rstrip("\n").split("\t", 7) for line in
            gzip.open(BASE / "n1-realm1-events.tsv.gz", "rt")]
    hits = [r for r in rows if r[1] == "damage" and r[2:5] == ["216", "1147", "59866"]]
    offsets = [int(re.search(r"gaze_tick:ms=(\d+)", r[7])[1]) - int(r[0]) for r in hits]
    assert len(hits) == 13 and sum(int(r[6]) for r in hits) == 18148
    assert set(offsets) <= {12074, 12075}
    window = [r for r in rows if 477000 <= int(r[0]) <= 488500 and
              (r[2] == "1147" or r[3] == "1147")]
    (OUT / "priest-events.tsv").write_text(
        "rel_ms\tevent_type\tsource_guid\ttarget_guid\tspell_id\tactor_entry\tvalue\tdetail\n" +
        "".join("\t".join(r) + "\n" for r in window))

    lines = gzip.open(OUT / "playerbots-window.txt.gz", "rt").read().splitlines()
    stamps = []
    for i, line in enumerate(lines):
        if match := re.search(r"app_ms=(\d+)", line):
            stamps.append((i, int(match[1])))
    indices = [i for i, _ in stamps]
    actions = []
    for i, line in enumerate(lines):
        if "Jeisdebnfive" not in line:
            continue
        selected = ("A:tribunal flee searing gaze -" in line and "PREREQ" not in line or
                    "A:reach party member to heal - OK" in line or "cast-vs-move" in line)
        if not selected:
            continue
        before = bisect.bisect_left(indices, i) - 1
        after = bisect.bisect_right(indices, i)
        assert before >= 0 and after < len(stamps)
        actions.append([line.split("\t", 1)[0], stamps[before][1] - 12074,
                        stamps[after][1] - 12074, line.split("\t", 1)[1]])
    assert any("issuer=reach party member to heal intent=1 result=yield" in a[3] for a in actions)
    (OUT / "action-brackets.tsv").write_text(
        "original_line\tprevious_trace_rel_ms\tnext_trace_rel_ms\tmessage\n" +
        "".join("\t".join(map(str, a)) + "\n" for a in actions))

    poses = {}
    for r in window:
        if r[2] == "1147" and r[7].startswith("pos:"):
            xyz = list(map(float, r[7][4:].split(",")))
            poses[int(r[0])] = {"xyz": xyz, "center_distance_2d": round(
                math.hypot(xyz[0] - 955.83, xyz[1] - 377.46), 3)}
    assert poses[480225]["center_distance_2d"] > 11.9
    assert poses[483228]["xyz"] == poses[484229]["xyz"]
    assert poses[485232]["xyz"] == poses[488231]["xyz"]
    channel_hits = [r for r in hits if 483042 <= int(r[0]) <= 484741]
    return_hits = [r for r in hits if int(r[0]) >= 482715]
    summary = {
        "run": 2501, "priest_guid": 1147, "gaze_guid": 216,
        "clock": {"app_ms_minus_rel_ms_observed": sorted(set(offsets)),
                  "action_brackets": "Adjacent global TRACE bounds; not exact action timestamps; ±1ms clock rounding."},
        "gaze": {"hits": len(hits), "damage": sum(int(r[6]) for r in hits),
                 "after_return_hits": len(return_hits),
                 "after_return_damage": sum(int(r[6]) for r in return_hits),
                 "during_estimated_penance_channel_hits": len(channel_hits),
                 "during_estimated_penance_channel_damage": sum(int(r[6]) for r in channel_hits)},
        "penance": {"base_cast_rel_ms": 483041, "channel_cast_rel_ms": 483042,
                    "remaining_samples_ms": [[483228, 1513], [484229, 512]],
                    "estimated_end_rel_ms": 484741,
                    "yielded_issuer": "reach party member to heal", "intent": "POSITIONING"},
        "positions": poses,
        "post_channel_displacement_2d": round(math.dist(
            poses[483228]["xyz"][:2], poses[485232]["xyz"][:2]), 3),
        "unresolved": ["Exact gaze MoveTo rejection reason; existing reject TRACE only covers healer reach.",
                       "Gaze request/collision result/accepted destination and spline launch/end were not sampled.",
                       "Cannot distinguish clipped endpoint, overwritten movement or wait lock after channel from this archive."]}
    assert summary["gaze"]["after_return_damage"] == 13960
    assert summary["gaze"]["during_estimated_penance_channel_damage"] == 5584
    (OUT / "analysis.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"hits": len(hits), "damage": 18148, "after_return_damage": 13960,
                      "channel_damage": 5584, "action_records": len(actions)}))


if __name__ == "__main__":
    main()
