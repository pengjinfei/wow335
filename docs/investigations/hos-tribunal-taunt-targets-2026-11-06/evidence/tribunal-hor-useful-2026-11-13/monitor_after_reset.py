"""Read-only bounded checkpoint snapshot; never imports or reruns the dispatch controller."""

import datetime
import json
import os
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
OUT = HERE / "brann-after-reset"
before = json.loads((OUT / "before-build.json").read_text())
os.environ["WOW335_MYSQL_RO_DEFAULTS"] = before["private_mysql_ro_defaults"]
helpers = runpy.run_path(str(HERE.parent / "tribunal-healer-smash-2026-11-12/run_checkpoint.py"))
query = helpers["query"]
if not (OUT / "run.json").exists():
    print("Server starting; no run registered yet")
else:
    run = json.loads((OUT / "run.json").read_text())
    attempt = int(run["attempt"])
    result = dict(at=datetime.datetime.now().astimezone().isoformat(), **run)
    result["terminal"] = query("SELECT r.finished_at,a.result,a.duration_ms,a.deaths,a.notes "
                               "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                               f"WHERE a.id={attempt}").rstrip("\n")
    for key, condition in [("latest_team", "detail LIKE 'team_stage:%'"),
                           ("latest_route", "detail LIKE 'route_progress:%'"),
                           ("latest_tank", "detail LIKE 'tank_state:%'")]:
        result[key] = query(f"SELECT rel_ms,detail FROM raidtest_events WHERE attempt_id={attempt} "
                            f"AND {condition} ORDER BY id DESC LIMIT 1").rstrip("\n")
    result["deaths"] = query("SELECT rel_ms,source_guid,target_guid,detail FROM raidtest_events "
                             f"WHERE attempt_id={attempt} AND event_type='death' ORDER BY id").splitlines()
    result["event_count"] = int(query(f"SELECT COUNT(*) FROM raidtest_events WHERE attempt_id={attempt}"))
    (OUT / "live-state.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))
