#!/usr/bin/env python3
"""Build realms 2-8 so eight full-run lanes can share one batch (scripts/clone-realm-dbs.sh's realm 1 +
scripts/make-realm.sh, plus the two things their comments list as manual: the realms' character canons must
be past the VH daily-reset day and the DungeonRouteDir must be absolute for realms 2+, which run in their own
CWD).

    python3 build_realms.py            # inspect only
    python3 build_realms.py --apply    # write
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
DIST = CORE / "env/dist"
PB_CONF = DIST / "etc/modules/playerbots.conf"
REALMS = range(2, 9)
RELATIVE_ROUTE = "Playerbots.DungeonRouteDir = modules/mod-playerbots/data/dungeon-routes"
ABSOLUTE_ROUTE = f"Playerbots.DungeonRouteDir = {CORE}/modules/mod-playerbots/data/dungeon-routes"


def run(*args, check=True):
    print("+", " ".join(str(a) for a in args), flush=True)
    subprocess.run([str(a) for a in args], check=check, cwd=ROOT)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    missing = [n for n in REALMS if not (DIST / "etc" / f"realm{n}" / "worldserver.conf").exists()]
    print("realms without perf conf:", missing or "none")
    if not args.apply:
        return
    assert missing == list(REALMS), "some realm confs already exist; not overwriting"
    # Route dir is read from the shared conf by every realm; realms 2+ run in their own CWD, and routegen-era
    # notes (make-realm.sh) record realm 2+ stalling at 0 yd with a relative path.
    text = PB_CONF.read_text()
    if RELATIVE_ROUTE in text:
        backup = PB_CONF.with_name(PB_CONF.name + ".bak-vh-1207")
        assert not backup.exists()
        shutil.copy2(PB_CONF, backup)
        PB_CONF.write_text(text.replace(RELATIVE_ROUTE, ABSOLUTE_ROUTE))
        print("playerbots.conf: DungeonRouteDir -> absolute (backup", backup.name, ")")
    else:
        assert ABSOLUTE_ROUTE in text, "unexpected DungeonRouteDir line"
    run("sh", ROOT / "scripts/clone-realm-dbs.sh", *REALMS)
    run("sh", ROOT / "scripts/make-realm.sh", *REALMS)
    for n in REALMS:
        assert (DIST / "etc" / f"realm{n}" / "worldserver.conf").exists()
        assert (CORE / "var" / f"realm{n}").exists()
    print("build complete")


if __name__ == "__main__":
    main()
