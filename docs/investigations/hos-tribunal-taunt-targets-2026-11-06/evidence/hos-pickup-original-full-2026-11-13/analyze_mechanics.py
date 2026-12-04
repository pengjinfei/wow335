"""Reuse existing checkpoint parsers in isolated archive views; never overwrite the original-entry summary."""

import contextlib
import gzip
import hashlib
import io
import json
from pathlib import Path
import runpy
import shutil
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
BASE = HERE.parent
MOVEMENT = BASE / "tribunal-healer-smash-2026-11-12/analyze_checkpoint.py"
PICKUP = BASE / "tribunal-pickup-action-2026-11-13/analyze_checkpoint.py"
OUTPUTS = ["movement-coverage.json", "movement-analysis.json.gz", "roster-audit.json", "guard-chains.json.gz",
           "pickup-analysis.json", "pickup-action-windows.json", "consecration-coverage.json",
           "hor-analysis.json", "hor-useless-windows.json"]


def covered(events):
    return any("tribunal_add_spawn:" in line and "\t27983\t" in line for line in events)


def main():
    manifest, records = {}, []
    for run in json.loads((HERE / "runs.json").read_text()):
        dest = HERE / f"realm{run['realm']}"
        if not (dest / "archived.json").exists():
            continue
        events = gzip.decompress((dest / "events.tsv.gz").read_bytes()).decode().splitlines()
        has_guards = covered(events)
        with tempfile.TemporaryDirectory(prefix="mechanics-view-", dir=HERE) as temp:
            view = Path(temp)
            for name in ["events.tsv.gz", "TribunalTaunt.txt.gz", "Playerbots.txt.gz", "terminal.tsv", "rosters"]:
                (view / name).symlink_to(dest / name, target_is_directory=name == "rosters")
                path = dest / name
                for source in path.glob("*.tsv") if path.is_dir() else [path]:
                    manifest[str(source.relative_to(ROOT))] = hashlib.sha256(source.read_bytes()).hexdigest()
            (view / "closure.json").symlink_to(dest / "archived.json")
            (view / "run.json").write_text(json.dumps(run) + "\n")
            helper = runpy.run_path(str(PICKUP if has_guards else MOVEMENT))
            helper["main"].__globals__["OUT" if has_guards else "RUN"] = view
            with contextlib.redirect_stdout(io.StringIO()):
                helper["main"]()
            if not has_guards:
                shutil.copy2(view / "analysis.json", view / "movement-coverage.json")
            for name in OUTPUTS:
                source = view / name
                if not source.exists():
                    continue
                if source.suffix == ".json":
                    text = source.read_text().replace(str(view), str(dest))
                    if name == "pickup-analysis.json":
                        value = json.loads(text)
                        value["limits"] = [s for s in value["limits"] if not s.startswith("Checkpoint never")]
                        value["scope"] = ("Original-entry cohort slot; reused checkpoint parser, "
                                          "independent full-run denominator.")
                        text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
                    (dest / name).write_text(text)
                elif name == "guard-chains.json.gz":
                    value = json.loads(gzip.decompress(source.read_bytes()))
                    assert len(value) == 1 and value[0]["run"] == run["run"]
                    # The reused single-checkpoint adapter reads its compatibility view as realm1.
                    value[0]["realm"] = run["realm"]
                    (dest / name).write_bytes(gzip.compress(
                        json.dumps(value, ensure_ascii=False, indent=2).encode(), mtime=0))
                else:
                    shutil.copy2(source, dest / name)
        records.append(dict(realm=run["realm"], run=run["run"], tribunal_guard_coverage=has_guards))
    for source in [Path(__file__), MOVEMENT, PICKUP,
                   BASE / "tribunal-hor-useful-2026-11-13/analyze_checkpoint.py",
                   BASE / "tribunal-handoff-review-2026-11-13/replay.py"]:
        manifest[str(source.relative_to(ROOT))] = hashlib.sha256(source.read_bytes()).hexdigest()
    (HERE / "mechanics-inputs.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (HERE / "mechanics-coverage.json").write_text(json.dumps(records, indent=2) + "\n")
    print(json.dumps(records))


if __name__ == "__main__":
    assert covered(["1\tstate\t1\t0\t0\t27983\t0\ttribunal_add_spawn:wave=1"])
    assert not covered(["1\tstate\t1\t0\t0\t27984\t0\ttribunal_add_spawn:wave=1"])
    main()
