#!/usr/bin/env python3
"""Closes raidtest_runs rows left open by earlier server stops (today: 103 on realm 1, ended 2026-10-08). Every
batch poller treats `finished_at IS NULL` as "that realm is busy", so one orphan parks the lane. Restart scripts
do this for their own realm; this does it for all eight (scripts/restart_realm.sh's statement, same semantics:
an attempt row only when the open run has none).

    python3 close_orphans.py            # list
    python3 close_orphans.py --apply
"""
import argparse
import subprocess

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
DBS = ["acore_characters"] + [f"acore_characters{n}" for n in range(2, 9)]
ATTEMPT_SQL = ("INSERT INTO raidtest_attempts (run_id, seq, result, duration_ms, deaths, notes) "
               "SELECT r.id, 1, 'aborted', 0, 0, 'worldserver restart mid-run (closed by close_orphans.py 2026-12-07)' "
               "FROM raidtest_runs r WHERE r.finished_at IS NULL "
               "AND NOT EXISTS (SELECT 1 FROM raidtest_attempts a WHERE a.run_id = r.id);")
CLOSE_SQL = "UPDATE raidtest_runs SET finished_at = NOW() WHERE finished_at IS NULL;"


def mysql(database, sql, password):
    return subprocess.run([MYSQL, "-h127.0.0.1", "-uacore", f"-p{password}", "-N", "-B", database, "-e", sql],
                          capture_output=True, text=True, check=True).stdout.strip()


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    for db in DBS:
        listing = mysql(db, "SELECT id, scenario_key, started_at FROM raidtest_runs "
                            "WHERE finished_at IS NULL ORDER BY id;", "acore")
        count = len(listing.splitlines()) if listing else 0
        print(f"{db}: {count} open")
        if count and not args.apply:
            print("  " + listing.replace("\n", "\n  "))
        elif count:
            mysql(db, ATTEMPT_SQL + " " + CLOSE_SQL, "acore")
            print(f"  closed {count}")


if __name__ == "__main__":
    main()
