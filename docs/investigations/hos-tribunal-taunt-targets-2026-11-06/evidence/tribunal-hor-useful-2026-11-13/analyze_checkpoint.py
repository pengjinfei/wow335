"""Reuse archive parsers and report actual taunts separately from unclocked USELESS evidence."""

import bisect
import collections
import contextlib
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
OUT = HERE / "brann-checkpoint"
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
INPUTS = {}


def read(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


def main():
    assert (OUT / "closure.json").exists(), "Analyze only the archived natural terminal"
    helper_path = HERE.parent / "tribunal-healer-smash-2026-11-12/analyze_checkpoint.py"
    read(helper_path)
    helpers = runpy.run_path(str(helper_path))
    helpers["main"].__globals__["RUN"] = OUT
    with contextlib.redirect_stdout(io.StringIO()):
        helpers["main"]()
    movement = json.loads((OUT / "analysis.json").read_text())
    (OUT / "movement-coverage.json").write_text(json.dumps(movement, ensure_ascii=False, indent=2) + "\n")
    roster = json.loads(read(OUT / "roster-audit.json"))["snapshots"]
    party = {int(re.search(r"Low: (\d+)$", r["guid"])[1]): r["spec"] for r in roster}
    movement["party"] = party
    (OUT / "analysis.json").write_text(json.dumps(movement, ensure_ascii=False, indent=2) + "\n")
    chain_path = HERE.parent / "tribunal-handoff-review-2026-11-13/replay.py"
    read(chain_path)
    chain = runpy.run_path(str(chain_path))
    analyze = chain["analyze"]
    shared = analyze.__globals__
    shared["read"] = read
    event = chain["EVENT"]
    rows = [event(line, i) for i, line in enumerate(gzip.decompress(
        read(OUT / "events.tsv.gz")).decode().splitlines(), 1)]
    spawns = [r for r in rows if r["entry"] == 27983 and r["detail"].startswith("tribunal_add_spawn:")]
    offsets = collections.Counter(int(m[1])-r["ms"] for r in rows
                                  if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r["detail"])))
    report = None
    if spawns and offsets:
        # Reuse the multi-realm reader through a temporary filename view; resolved inputs retain real archive paths.
        with tempfile.TemporaryDirectory(prefix="hos-hor-replay-", dir="/private/tmp") as temp:
            (Path(temp) / "realm1").symlink_to(OUT, target_is_directory=True)
            shared["COHORT"] = Path(temp)
            report = analyze(1)
        (OUT / "guard-chains.json.gz").write_bytes(gzip.compress(
            json.dumps([report], ensure_ascii=False, indent=2).encode(), mtime=0))
    tank = next(g for g, role in party.items() if "prot" in role)
    lines = gzip.decompress(read(OUT / "Playerbots.txt.gz")).decode(errors="replace").splitlines()
    trace = gzip.decompress(read(OUT / "TribunalTaunt.txt.gz")).decode().splitlines()
    fields = chain["FIELDS"]
    name = next(fields(line)["bot"] for line in trace
                if line.startswith("tribunal-move ") and f"Low: {tank} " in line)
    offset = offsets.most_common(1)[0][0] if offsets else None
    anchors = [(i, int(m[1])-offset) for i, line in enumerate(lines, 1)
               if offset is not None and (m := re.search(r"app_ms=(\d+)", line))]
    anchor_lines = [i for i, _ in anchors]
    useless = []
    for i, line in enumerate(lines, 1):
        if line != f"{name} A:hand of reckoning - USELESS":
            continue
        k = bisect.bisect_left(anchor_lines, i)
        bounds = [anchors[k-1][1], anchors[k][1]] if k and k < len(anchors) else None
        held = ([r for g in report["guards"] for r in g["trace"] if bounds and
                bounds[0] <= r["ms"] <= bounds[1] and r["tag"] == "tribunal-taunt-candidate" and
                int(r["fields"]["victim"]) == tank and r["fields"]["current"] == r["fields"]["guard"]]
                if report else [])
        useless.append(dict(line=i, raw=line, rel_ms_bracket=bounds, held_current_candidates_in_bracket=held))
    (OUT / "hor-useless-windows.json").write_text(json.dumps(useless, ensure_ascii=False, indent=2) + "\n")
    hor = ([dict(guard=g["guard"], wave=g["wave"], **c) for g in report["guards"] for c in g["hor_checks"]]
           if report else [])
    summary = dict(run=json.loads(read(OUT / "run.json")), terminal=movement,
                   guards=len(spawns), clock_offsets=dict(offsets),
                   hor_hits_by_observed_victim=dict(collections.Counter(c["classification"] for c in hor)),
                   hor_checks=hor, tank_hor_useless_raw_rows=len(useless),
                   useless_brackets_with_held_current_candidate=sum(bool(r["held_current_candidates_in_bracket"])
                                                                  for r in useless),
                   native_deaths=[r for r in rows if r["kind"] == "death" and r["source"] in party],
                   mechanic_acceptance="Unclocked USELESS plus nearby victim samples is temporal evidence, "
                                       "not a direct branch trace; inspect representative windows before accepting.",
                   limits=["Actual taunts, positive damage and observed victim changes are retained independently.",
                           "8-second windows can overlap; snapshots do not provide a continuous threat table.",
                           "Checkpoint results never enter the original-entry denominator.",
                           "No paired live baseline establishes performance equivalence or net survival benefit."])
    (OUT / "hor-analysis.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    read(Path(__file__))
    (OUT / "hor-analysis-inputs.json").write_text(json.dumps(INPUTS, indent=2) + "\n")
    print(json.dumps(dict(result=movement["result"], duration_ms=movement["duration_ms"], guards=len(spawns),
                          hor=summary["hor_hits_by_observed_victim"], useless=len(useless)), ensure_ascii=False))


if __name__ == "__main__":
    main()
