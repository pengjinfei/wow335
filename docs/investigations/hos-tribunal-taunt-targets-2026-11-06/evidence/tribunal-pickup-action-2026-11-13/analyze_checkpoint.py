"""Reuse archive parsers and retain bracket precision for the new pickup action."""

import bisect
import collections
import gzip
import hashlib
import json
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
OUT = HERE / "brann-checkpoint"
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
INPUTS = {}


def read(path):
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


def bounds(number, anchors):
    k = bisect.bisect_left([line for line, _ in anchors], number)
    return [anchors[k-1][1], anchors[k][1]] if 0 < k < len(anchors) else None


def main():
    assert (OUT / "closure.json").exists(), "Analyze only the natural terminal archive"
    old = HERE.parent / "tribunal-hor-useful-2026-11-13/analyze_checkpoint.py"
    read(old)
    previous = runpy.run_path(str(old))
    previous["main"].__globals__["OUT"] = OUT
    previous["main"]()
    parser = HERE.parent / "tribunal-handoff-review-2026-11-13/replay.py"
    read(parser)
    helpers = runpy.run_path(str(parser))
    report = json.loads(gzip.decompress(read(OUT / "guard-chains.json.gz")))[0]
    offset = report["app_minus_rel_ms"]
    tank = next(int(g) for g, role in report["party"].items() if "prot" in role)
    events = [helpers["EVENT"](line, i) for i, line in enumerate(
        gzip.decompress(read(OUT / "events.tsv.gz")).decode().splitlines(), 1)]
    trace = gzip.decompress(read(OUT / "TribunalTaunt.txt.gz")).decode().splitlines()
    name = next(helpers["FIELDS"](line)["bot"] for line in trace
                if line.startswith("tribunal-move ") and f"Low: {tank} " in line)
    lines = gzip.decompress(read(OUT / "Playerbots.txt.gz")).decode(errors="replace").splitlines()
    anchors = [(i, int(m[1])-offset) for i, line in enumerate(lines, 1)
               if (m := re.search(r"app_ms=(\d+)", line))]
    hor = [e for e in events if e["source"] == tank and e["kind"] == "spell" and e["spell"] == 62124]
    windows, proposals = [], []
    for i, line in enumerate(lines, 1):
        if line.startswith(f"{name} PUSH:tribunal pickup protector - "):
            assert " - 54.000000 " in line
            proposals.append(dict(line=i, raw=line, rel_ms_bracket=bounds(i, anchors)))
        if not line.startswith(f"{name} A:tribunal pickup protector - ") or line.endswith(" - PREREQ"):
            continue
        span = bounds(i, anchors)
        status = line.rsplit(" - ", 1)[1]
        hits = [e for e in hor if status == "OK" and span and span[0]-3 <= e["ms"] <= span[1]+3]
        windows.append(dict(line=i, raw=line, status=status, rel_ms_bracket=span,
                            candidate_native_62124=hits, unique_native_alignment=len(hits) == 1))
    checks = [dict(guard=g["guard"], **c) for g in report["guards"] for c in g["hor_checks"]]
    for window in windows:
        if not window["unique_native_alignment"]:
            continue
        hit = window["candidate_native_62124"][0]
        window["guard_check"] = next((c for c in checks if c["hit"]["line"] == hit["line"]), None)
    (OUT / "pickup-action-windows.json").write_text(json.dumps(
        dict(proposals=proposals, actions=windows), ensure_ascii=False, indent=2) + "\n")
    guards = {g["guard"] for g in report["guards"]}
    casts = [e for e in events if e["source"] == tank and e["kind"] == "spell" and e["spell"] == 48819]
    ticks = [e for e in events if e["source"] == tank and e["kind"] == "damage" and e["spell"] == 48819 and
             e["value"] > 0 and e["target"] in guards]
    near = []
    for window in windows:
        if not window["unique_native_alignment"]:
            continue
        hit = window["candidate_native_62124"][0]
        previous_cast = next((e for e in reversed(casts) if e["ms"] < hit["ms"]), None)
        next_cast = next((e for e in casts if e["ms"] > hit["ms"]), None)
        near.append(dict(taunt=hit, previous_cast=previous_cast, next_cast=next_cast,
                         next_cast_after_taunt_ms=next_cast["ms"]-hit["ms"] if next_cast else None,
                         guard_ticks_within_2s=[e for e in ticks if abs(e["ms"]-hit["ms"]) <= 2000]))
    (OUT / "consecration-coverage.json").write_text(json.dumps(
        dict(casts=casts, positive_guard_ticks=len(ticks), pickup_windows=near,
             limit="Temporal coverage only; no paired baseline or counterfactual cast schedule."), indent=2) + "\n")
    oks = [w for w in windows if w["status"] == "OK"]
    aligned = [w for w in oks if w["unique_native_alignment"]]
    run = json.loads(read(OUT / "run.json"))
    summary = dict(**run, proposals=len(proposals),
                   action_statuses=dict(collections.Counter(w["status"] for w in windows)),
                   uniquely_aligned_OK=len(aligned), ambiguous_or_unclocked_OK=len(oks)-len(aligned),
                   aligned_observed_victim=dict(collections.Counter(
                       w["guard_check"]["classification"] if w["guard_check"] else "unresolved" for w in aligned)),
                   global_hor_rows=[dict(line=i, raw=line, rel_ms_bracket=bounds(i, anchors))
                                    for i, line in enumerate(lines, 1)
                                    if line.startswith(f"{name} A:hand of reckoning - ") and
                                    not line.endswith(" - PREREQ")],
                   deaths=[e for e in events if e["kind"] == "death" and e["source"] in
                           {int(g) for g in report["party"]}],
                   normal_exit_raw_rows=[dict(line=i, raw=line) for i, line in enumerate(lines, 1)
                                         if "gossip item=39" in line and "Brann" in line],
                   limits=["Action rows have clock brackets, not exact timestamps or direct isUseful reasons.",
                           "A unique native cast in a bracket supports attribution; "
                           "ambiguous windows remain unresolved.",
                           "Observed victim changes do not prove sustained threat or net survival benefit.",
                           "Checkpoint never enters the original-entry denominator."])
    (OUT / "pickup-analysis.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    read(Path(__file__))
    (OUT / "pickup-analysis-inputs.json").write_text(json.dumps(INPUTS, indent=2) + "\n")
    print(json.dumps({k: summary[k] for k in ["run", "proposals", "action_statuses", "uniquely_aligned_OK",
                                             "aligned_observed_victim"]}, ensure_ascii=False))


if __name__ == "__main__":
    assert bounds(3, [(1, 10), (4, 20)]) == [10, 20]
    assert bounds(0, [(1, 10), (4, 20)]) is None
    assert bounds(5, [(1, 10), (4, 20)]) is None
    main()
