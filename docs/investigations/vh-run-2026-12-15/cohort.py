"""Verify repeated VH entrance batches against the first batch's frozen inputs and closure records."""
import gzip
import json
import re
from pathlib import Path
from statistics import median
import sys


base = Path(__file__).resolve().parent
reference = None
durations = []
attempts = set()
starts = deaths = kills = zero = 0
for path in map(Path, sys.argv[1:]):
    d = base / path.name
    frozen = json.loads((d / "inputs.json").read_text())
    del frozen["at"]
    if reference is None:
        reference = frozen
    assert frozen == reference, [k for k in frozen if frozen[k] != reference[k]]
    close = json.loads((d / "closure.json").read_text())
    assert all(close[k] for k in ("owned_processes_absent", "configs_restored", "pmon_restored"))
    assert not close["listeners"] and len(close["unfinished"]) == 6 and not any(close["unfinished"].values())
    assert close["dispatched_runs"] == 6 and close["frozen_inputs_unchanged"] == len(frozen["sha256"])
    assert (d / "DEATHS.md").read_bytes() == (path / "DEATHS.md").read_bytes()
    runs = json.loads((d / "runs.json").read_text())
    assert sorted(r["realm"] for r in runs) == list(range(1, 7))
    for run in runs:
        key = run["realm"], run["attempt"]
        assert key not in attempts and run["closed"] and run["scenario"] == "heroic-vh-run-h5g"
        attempts.add(key)
        folder = path / ("realm%d" % run["realm"])
        row = (folder / "terminal.tsv").read_text().strip()
        assert row == run["terminal_row"]
        result, duration, count = row.split("\t")[3:6]
        kills += result == "kill"
        rows = re.findall(r"^\| \d+ \| " + re.escape(path.name + "/" + folder.name) + r" \|",
                          (d / "DEATHS.md").read_text(), re.M)
        assert (not rows) == (int(count) == 0)
        zero += not rows
        deaths += len(rows)
        durations.append(int(duration))
        with gzip.open(folder / "Playerbots.txt.gz", "rb") as log:
            n = sum(b"gossip item=0 Lieutenant Sinclari" in line for line in log)
        assert n >= 1
        starts += n
    print(path.name, "verified")
assert durations
print(len(attempts), "runs,", kills, "kills,", zero, "without deaths,", deaths, "deaths,", starts-len(attempts), "restarts")
print("min / median / max (ms)", min(durations), median(durations), max(durations))
print(reference["binary"], reference["repositories"]["playerbots"]["diff_sha256"])
