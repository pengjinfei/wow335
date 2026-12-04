"""Compare archived RD selection and newly proposed HoR ticks; never dispatch a run."""

import bisect
import collections
import gzip
import hashlib
import json
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
BASE = HERE.parent
INPUTS = {}


def read(path):
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


parser = BASE / "tribunal-handoff-review-2026-11-13/replay.py"
read(parser)
for dependency in [BASE / "hos-original-full-2026-11-13/analyze.py",
                   BASE / "tribunal-gaze-movement-2026-11-11/analyze.py", ROOT / "scripts/audit_roster_snapshots.py"]:
    read(dependency)
helpers = runpy.run_path(str(parser))
sources = [(BASE / "hos-original-full-2026-11-13" / f"realm{i}", r, "previous_binary_original_entry")
           for i, r in enumerate(json.loads(gzip.decompress(read(parser.parent / "guard-chains.json.gz"))), 1)]
for folder in ("brann-checkpoint", "brann-after-reset"):
    path = BASE / "tribunal-hor-useful-2026-11-13" / folder
    report = json.loads(gzip.decompress(read(path / "guard-chains.json.gz")))[0]
    sources.append((path, report, "current_binary_checkpoint"))
summaries, tick_reports, wave_reports = [], [], []
for path, report, version in sources:
    party = {int(g): spec for g, spec in report["party"].items()}
    tank = next(g for g, spec in party.items() if "prot" in spec)
    offset = report["app_minus_rel_ms"]
    guards = report["guards"]
    loss = report["mage_death"]["ms"] if report["mage_death"] else float("inf")
    live_guards = [g for g in guards if g["spawn"]["ms"] < loss]
    gates, ready, pools = collections.Counter(), [], collections.Counter()
    for guard in live_guards:
        end = min(guard["spawn"]["ms"]+12000, loss)
        selected = [t for t in guard["trace"] if guard["spawn"]["ms"] <= t["ms"] <= end]
        gates.update(t["fields"]["gate"] for t in selected if t["tag"] == "tribunal-taunt-candidate")
        for row in selected:
            f = row["fields"]
            if (row["tag"] != "tribunal-rd-prehit" or f["strict_result"] != "255" or
                    any(f[k] != "0" for k in ("cd_ms", "gcd_ms")) or f["lost_control"] != "false" or
                    f["channeling"] != "false" or f["effect_candidate"] != "true"):
                continue
            candidate = next((t for t in selected if t["tag"] == "tribunal-taunt-candidate" and
                              t["fields"]["app_ms"] == f["app_ms"]), None)
            if candidate and candidate["fields"]["gate"] == "outside_melee":
                ready.append(dict(guard=guard["guard"], candidate=candidate, probe=row))
                pools[int(f["effect_pool"])] += 1
    wave8 = []
    for g in guards:
        if g["wave"] != 8:
            continue
        wave8.append(dict(guard=g["guard"], spawn=g["spawn"]["ms"], before_first_mage_loss=g["spawn"]["ms"] < loss,
                          first_candidate=g["first_candidate"], first_taunt=g["first_taunt"],
                          first_tank_damage=g["first_tank_damage"],
                          lead_melee_damage_by_role=g["lead_melee_damage_by_role"]))
    wave_reports.append(dict(realm=report["realm"], run=report["run"], version=version, guards=wave8))
    lines = gzip.decompress(read(path / "Playerbots.txt.gz")).decode(errors="replace").splitlines()
    traces = gzip.decompress(read(path / "TribunalTaunt.txt.gz")).decode().splitlines()
    name = next(helpers["FIELDS"](line)["bot"] for line in traces
                if line.startswith("tribunal-move ") and f"Low: {tank} " in line)
    anchors = [(i, int(m[1])-offset) for i, line in enumerate(lines, 1)
               if (m := re.search(r"app_ms=(\d+)", line))]
    anchor_lines = [i for i, _ in anchors]

    def bracket(number, anchors=anchors, anchor_lines=anchor_lines):
        k = bisect.bisect_left(anchor_lines, number)
        return [anchors[k-1][1], anchors[k][1]] if 0 < k < len(anchors) else None

    ticks = [i for i, line in enumerate(lines) if line == f"{name} --- AI Tick ---"]
    pending = []
    for start, end in zip(ticks, ticks[1:] + [len(lines)], strict=True):
        own = [dict(line=i+1, raw=lines[i], rel_ms_bracket=bracket(i+1))
               for i in range(start, end) if lines[i].startswith(name + " ")]
        proposed = next((r for r in own if r["raw"].startswith(f"{name} PUSH:hand of reckoning ")), None)
        if not proposed or not proposed["rel_ms_bracket"]:
            continue
        lower, upper = proposed["rel_ms_bracket"]
        if upper >= loss or not any(g["spawn"]["ms"] <= lower <= g["spawn"]["ms"]+12000 for g in live_guards):
            continue
        result = next((r for r in own if r["raw"].endswith(" - OK") and f"{name} A:" in r["raw"]), None)
        attempts = [r for r in own if r["raw"].startswith(f"{name} A:hand of reckoning ")]
        pending.append(dict(proposal=proposed, successful_action=result, hor_action_rows=attempts, raw_tick=own))
    tick_reports.append(dict(realm=report["realm"], run=report["run"], version=version, ticks=pending))
    preempted = [t for t in pending if not t["hor_action_rows"] and t["successful_action"]]
    blockers = collections.Counter(t["successful_action"]["raw"].split(" A:", 1)[1].rsplit(" - ", 1)[0]
                                  for t in preempted)
    summaries.append(dict(realm=report["realm"], run=report["run"], version=version,
                          raw_result=report["result"], guard_count=len(guards), before_first_mage_loss=len(live_guards),
                          candidate_gate_samples=dict(gates), ready_RD_outside_melee_rows=len(ready),
                          ready_RD_outside_melee_distinct_guards=len({r["guard"] for r in ready}),
                          effect_pool_histogram=dict(pools), ready_RD_outside_melee=ready,
                          newly_proposed_HoR_ticks=len(pending), HoR_not_reached_before_OK=len(preempted),
                          HoR_not_reached_before_OK_by_action=dict(blockers)))

latest = next(r for r in tick_reports if r["run"] == 2509)
focus = [t for t in latest["ticks"] if 408000 <= t["proposal"]["rel_ms_bracket"][0] <= 409900]
assert len(summaries) == 7 and sum(s["guard_count"] for s in summaries) == 222
assert len(focus) == 1 and not focus[0]["hor_action_rows"]
assert focus[0]["successful_action"]["raw"].endswith(" A:consecration - OK")
assert focus[0]["proposal"]["line"] == 58167 and focus[0]["successful_action"]["line"] == 58184
new = next(s for s in summaries if s["run"] == 2509)
assert any(r["probe"]["fields"]["effect_pool"] == "5" and r["guard"] == 214
           and r["probe"]["ms"] == 409351 for r in new["ready_RD_outside_melee"])
for filename, value in [("summary.json", summaries), ("wave8-comparison.json", wave_reports),
                        ("hor-ticks.json.gz", tick_reports), ("run2509-focus.json", focus)]:
    data = (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
    (HERE / filename).write_bytes(gzip.compress(data, mtime=0) if filename.endswith(".gz") else data)
read(Path(__file__))
(HERE / "inputs.json").write_text(json.dumps(INPUTS, indent=2) + "\n")
print(json.dumps([{k: v for k, v in r.items() if k not in ("ready_RD_outside_melee", "candidate_gate_samples")}
                  for r in summaries], ensure_ascii=False, indent=2))
