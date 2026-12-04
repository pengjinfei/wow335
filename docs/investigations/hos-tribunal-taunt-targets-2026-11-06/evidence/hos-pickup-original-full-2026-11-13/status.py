"""Read-only bounded snapshot of the five already registered original-entry slots."""

import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
HELPERS = runpy.run_path(str(HERE / "run.py"))
query = HELPERS["query"]


def main():
    if not (HERE / "runs.json").exists():
        print("Starting servers; no registered slots yet")
        return
    records = []
    for run in json.loads((HERE / "runs.json").read_text()):
        realm, attempt = run["realm"], run["attempt"]
        terminal = query("SELECT r.finished_at,a.result,a.duration_ms,a.deaths "
                         "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                         f"WHERE a.id={attempt}", realm).strip()
        latest = {}
        for label, prefix in [("team", "team_stage:"), ("route", "route_progress:"), ("tank", "tank_state:")]:
            latest[label] = query("SELECT rel_ms,detail FROM raidtest_events "
                                  f"WHERE attempt_id={attempt} AND detail LIKE '{prefix}%' "
                                  "ORDER BY id DESC LIMIT 1", realm).strip()
        deaths = query("SELECT rel_ms,source_guid,target_guid,detail FROM raidtest_events "
                       f"WHERE attempt_id={attempt} AND event_type='death' ORDER BY id", realm).splitlines()
        bosses = query("SELECT actor_entry,MIN(rel_ms),MAX(rel_ms) FROM raidtest_events "
                       f"WHERE attempt_id={attempt} AND event_type='damage' "
                       "AND actor_entry IN (27977,27975,27978) GROUP BY actor_entry", realm).splitlines()
        records.append(dict(realm=realm, run=run["run"], attempt=attempt, terminal=terminal,
                            latest=latest, deaths=deaths, boss_activity=bosses))
    result = dict(at=HELPERS["now"](), rows=records)
    (HERE / "status-latest.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    with (HERE / "status-history.jsonl").open("a") as stream:
        stream.write(json.dumps(result, ensure_ascii=False) + "\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
