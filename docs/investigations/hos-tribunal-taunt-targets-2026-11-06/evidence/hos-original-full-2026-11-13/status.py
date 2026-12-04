"""Read-only phase snapshots for the five already-dispatched slots."""

import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
HELPERS = runpy.run_path(str(HERE / "run.py"))
query = HELPERS["query"]


def main():
    runs = json.loads((HERE / "runs.json").read_text())
    records = []
    for run in runs:
        attempt, realm = run["attempt"], run["realm"]
        bosses = query("SELECT actor_entry,MIN(rel_ms),MAX(rel_ms),SUM(value) FROM raidtest_events "
                       f"WHERE attempt_id={attempt} AND event_type='damage' "
                       "AND actor_entry IN (27977,27975,27978) GROUP BY actor_entry", realm)
        death = query("SELECT rel_ms,source_guid,target_guid,detail FROM raidtest_events "
                      f"WHERE attempt_id={attempt} AND event_type='death' ORDER BY id LIMIT 1", realm)
        records.append(dict(realm=realm, run=run["run"], closed=run["closed"],
                            boss_damage=[line.split("\t") for line in bosses.splitlines()],
                            first_death=death.rstrip("\n")))
    snapshot = dict(at=HELPERS["now"](), rows=records)
    (HERE / "phase-latest.json").write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
    with (HERE / "phase-history.jsonl").open("a") as stream:
        stream.write(json.dumps(snapshot, ensure_ascii=False) + "\n")
    print(json.dumps(snapshot, ensure_ascii=False))


if __name__ == "__main__":
    main()
