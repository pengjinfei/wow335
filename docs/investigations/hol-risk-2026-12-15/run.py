"""HoL heroic risk regression, home-mbp, r1 through r25 and cross-check. See PLAN.md and RESULTS.md."""
import argparse
import sys
import datetime
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import time
import tempfile
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
ROOT = next(p for p in BASE.parents if (p / "docs/START-HERE.md").exists())
CORE = ROOT / "azerothcore-wotlk"
EVIDENCE = ROOT / "docs/investigations/hos-tribunal-taunt-targets-2026-11-06/evidence"
HELPERS = runpy.run_path(str(EVIDENCE / "tribunal-healer-smash-2026-11-12/run_checkpoint.py"))
query, unfinished, sha = (HELPERS[name] for name in ("query", "unfinished", "sha"))
# key: scenario, map, route, PreparationX marker, kill marker in the scenario, preflight and dispatch reset budgets (s)
DUNGEONS = dict(
    uk=("heroic-uk-run-h5g", 574, "574-utgarde-keep.route", "153.8", "KillOnInstanceData = 2:3", 7200, 6900),
    nexus=("heroic-nexus-run-h5g", 576, "576-the-nexus.route", "145.9", "KillOnBossState = 3", 7200, 6900),
    an=("heroic-an-run-h5g", 601, "601-azjol-nerub.route", "413.3", "KillOnBossState = 2", 7200, 6900),
    oc=("heroic-oc-run-h5g", 578, "578-the-oculus.route", "1055.9", "KillOnInstanceData = 3:3", 7200, 6900),
    ak=("heroic-ak-run-h5g", 619, "619-ahnkahet.route", "333.4", "KillOnBossState = 3", 7200, 6900),
    dtk=("heroic-dtk-run-h5g", 600, "600-drak-tharon-keep.route", "-517.3", "KillOnBossState = 4", 7200, 6900),
    vh=("heroic-vh-run-h5g", 608, "608-violet-hold.route", "1808.8", "KillOnBossState = 2", 7200, 6900),
    gd=("heroic-gd-run-h5g", 604, "604-gundrak.route", "1882.3", "KillOnBossState = 3", 7200, 6900),
    hos=("heroic-hos-run-h5g", 599, "599-halls-of-stone.route", "1153.24", "KillOnBossState = 3", 7200, 6900),
    spark=("heroic-hol-ionar-h5g", 602, "602-halls-of-lightning.route", "1140.0", "BossEntry = 28546", 1800, 1500),
    hol=("heroic-hol-run-h5g", 602, "602-halls-of-lightning.route", "1331.5", "KillOnBossState = 2", 7200, 6900),
    cos=("heroic-cos-run-h5g", 595, "595-culling-of-stratholme.route", "2045.0", "KillOnInstanceData = 0:11", 7200, 6900),
    up=("heroic-up-run-h5g", 575, "575-utgarde-pinnacle.route", "584.1", "KillOnInstanceData = 3:3", 7200, 6900),
    fos=("heroic-fos-run-h5g", 632, "632-forge-of-souls.route", "4923.0", "KillOnBossState = 1", 7200, 6900),
    toc=("heroic-toc5-run-h5g", 650, "650-trial-of-the-champion.route", "805.2", "KillOnBossState = 2", 7200, 6900),
    pos=("heroic-pos-run-h5g", 658, "658-pit-of-saron.route", "436.0", "KillOnInstanceData = 2:3", 7200, 6900),
    hor=("heroic-hor-run-h219", 668, "668-halls-of-reflection.route", "5239.0", "KillOnBossState = 2", 4500, 4200),
)
PLAN = {int(n): key for n, key in (item.split(":") for item in sys.argv[sys.argv.index("--plan") + 1].split(","))}
assert PLAN and set(PLAN) <= set(range(1, 9)) and set(PLAN.values()) <= set(DUNGEONS), PLAN
REALMS = sorted(PLAN)
ROSTER = "mod-raidtest-roster-heroic5gear-n5talents-v2.conf"
# HoR heroic requires average item level 219 (dungeon_access_template); the user gave HoR its own 219 tier.
ROSTERS = {key: "mod-raidtest-roster-heroic5gear219-n5talents-v1.conf" if key == "hor" else ROSTER for key in DUNGEONS}
BATCH = sys.argv[sys.argv.index("--batch") + 1]
# Full batch (events, logs) goes to the untracked data dir; small files are mirrored next to this script for git.
DATA = Path(os.environ.get("WOW335_DATA", ROOT.parent / "wow335-data")) / "investigations" / BASE.name
OUT = DATA / BATCH
GIT_OUT = BASE / BATCH
BIG = ("*.gz", "runtime.txt", "pmon.json", "*.swap")
OUT.mkdir(parents=True, exist_ok=True)


def dungeon(n):
    """scenario, map, route, PreparationX marker, kill marker, preflight and dispatch budgets of realm n's dungeon."""
    return DUNGEONS[PLAN[n]]
BINARY = CORE / "var/bin/ws-hol-risk1"
BINARY_SHA = "6725c9c0358b3aae9a2abef2303b884d10f9b6f8c2d69973ccd5ae015f17ace1"
HEADS = dict(core="fc3f07418", playerbots="a1b04cf8", raidtest="557d7a3")
RAIDTEST_DIFF_SHA = CORE_DIFF_SHA = hashlib.sha256(b"").hexdigest()
PLAYERBOTS_DIFF_SHA = "2966a87cf071897dfc7f7c2c2088bd1163b2eb36398a5b394d71d83dd2fdca4d"
CORE_DIFF_FILES = set()
RAIDTEST_DIFF_FILES = set()
PLAYERBOTS_DIFF_FILES = {"data/dungeon-routes/602-halls-of-lightning.route"} | {
    f"src/Ai/Dungeon/HoL/{f}" for f in ("HoLMultipliers.cpp", "HoLMultipliers.h", "HoLTriggers.h", "HoLStrategy.cpp")}
if BATCH in ("r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "cross", "r12", "r13", "r14", "r15", "r16", "r17", "cross16", "s16", "s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk2"
    BINARY_SHA = "b45e877f786888ddfde09c8d5f376138e7da73e7301de47f6d225599620274f7"
    PLAYERBOTS_DIFF_SHA = "0dc2e1ebbe2ea7a0f59c1e6c4018289da1945b3bc091e084751cb0ce031846c3"
    PLAYERBOTS_DIFF_FILES.update(f"src/Ai/Dungeon/HoL/{f}" for f in (
        "HoLActionContext.h", "HoLActions.cpp", "HoLActions.h", "HoLTriggerContext.h", "HoLTriggers.cpp"))
if BATCH == "r3":
    BINARY = CORE / "var/bin/ws-hol-risk3"
    BINARY_SHA = "8768384a7d17d312583278e1e0b607927478eb5ab22cf4fb082df8a5dac65659"
    PLAYERBOTS_DIFF_SHA = "8d22781e82c148d2488355715df1208575d600b1abf7f3863309f3a1c389fa87"
    PLAYERBOTS_DIFF_FILES.add("src/Ai/Base/Actions/DungeonRunActions.cpp")
if BATCH in ("r4", "r6"):
    # Risk2 sources and binary, with the r3 route (no short pull at 324).
    PLAYERBOTS_DIFF_SHA = "c779744fe1dd554760567917ef57be3b22ed292f5d02d682d8f1de2bc4f32f58"
if BATCH == "r5":
    # Risk2 sources and binary, with the west pull spot at 700.
    PLAYERBOTS_DIFF_SHA = "bca80f784015059cb27153854c256adf24695a853ba195eec8b6eb651edd1eee"
if BATCH in ("r7", "r8", "r9", "r10", "r11", "cross", "r12", "r13", "r14", "r15", "r16", "r17", "cross16", "s16", "s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk7"
    BINARY_SHA = "8ba18a174314a5fe7ce2c763ec673be88e65102aa1fdf04c48142eb5e38efccb"
    PLAYERBOTS_DIFF_SHA = "588ca959d340babdf5005564912180d358b7e9402c5b18c3c6820681edcf641d"
    PLAYERBOTS_DIFF_FILES.update(f"src/Ai/Base/Actions/DungeonRunActions.{ext}" for ext in ("cpp","h"))
if BATCH == "r8":
    PLAYERBOTS_DIFF_SHA = "dc8cbf58b759aeae707fb2b8c58ca455f64aa251d1998fd95f0ef847aa7adb2c"
if BATCH == "r9":
    BINARY = CORE / "var/bin/ws-hol-risk9"
    BINARY_SHA = "2c1d4b6d489ce7d1e1739d5e32aa10e192dcd3194bf7ea1a7942c677f37abeeb"
    PLAYERBOTS_DIFF_SHA = "151a5c45492c1a055f8708c30e3333c8a4af74824f2e202592fd38378668a139"
if BATCH in ("r10", "r11", "cross", "r12", "r13", "r14", "r15", "r16", "r17", "cross16", "s16", "s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk10"
    BINARY_SHA = "073b89c8ca68e9ccfcc71b29e8a73dd7c46ea44bfec685f295b547d1fdf6a1be"
    PLAYERBOTS_DIFF_SHA = "bb333e681caace905a3ba515ab1d2989dfb0a845e69023052ae588e73c07e024"
if BATCH in ("r12", "r13", "r14", "r15", "r16", "r17", "cross16", "s16", "s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk12"
    BINARY_SHA = "bb52eacbbdbeaee644ca35aa5cb84ea39867f8797543320b0d10db6ffea93a3f"
    PLAYERBOTS_DIFF_SHA = "928e9dc6996a6c06d3c4b139694ba7b774eeaa0e61c4b729aef284e0805a549f"
if BATCH in ("r13", "r14", "r15", "r16", "r17", "cross16", "s16", "s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk13"
    BINARY_SHA = "fe700538a0efc41b12861922d79b5662fc565a078098b69b88a4b9cb185d0c76"
    PLAYERBOTS_DIFF_SHA = "d3657eee3402089024a9dd4e1ef061b719d64405d0ac71e20a4c192eb61ef906"
if BATCH in ("r14", "r15", "r16", "r17", "cross16", "s16", "s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    PLAYERBOTS_DIFF_SHA = "a64e1b4fc23553b979cc99f0d3fff251640947916f1395350183083369b4c735"
if BATCH in ("r16", "r17", "cross16", "s16", "s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk16"
    BINARY_SHA = "a1282342a0902f333244a61c51d15147f410f75f709cddb041e736cf2e6b40f4"
    PLAYERBOTS_DIFF_SHA = "ad9c2a493c7b328394423bdb9ecd053e929795a39098923a7a7a6904bcd65bed"
if BATCH in ("s18", "r18", "r19", "cross18", "s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk18"
    BINARY_SHA = "d407d2fcd2e619ca52343a44bf7d8360220bb3ed43c30cb3d834763a96bbdb16"
    PLAYERBOTS_DIFF_SHA = "3020d6776dd89189a2d46d0e7dc5106d8352cdd11fd66a8bc1f360abe60825a8"
if BATCH in ("s20", "r20", "r21", "cross20", "s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk20"
    BINARY_SHA = "33340accdf345fe1463b7368e4ca9aee37246cfaba2e2852fd2d6d6175bd116e"
    PLAYERBOTS_DIFF_SHA = "eb7c648f961c75e54b0782cc677e8549737c7c1e6a622ab85187818c4115cbe6"
if BATCH in ("s22", "r22", "r23", "cross22", "r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk22"
    BINARY_SHA = "f3e3fbc935517e8fb760d32f51daa1e60fce835ee7447f6238492245c8604da2"
    PLAYERBOTS_DIFF_SHA = "5df79852ac19008189f1460efe05e2d7110fbae535fd272bd724a6a15af87d13"
if BATCH in ("r24", "r25", "cross24", "r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk22"
    BINARY_SHA = "f3e3fbc935517e8fb760d32f51daa1e60fce835ee7447f6238492245c8604da2"
    PLAYERBOTS_DIFF_SHA = "2deb5f17a4cb5687a73048edbc1bc141eba4a50defc900148d26b6c22a9e5a69"
if BATCH in ("r26", "r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk26"
    BINARY_SHA = "5e95a5d071a0da473203383e655a61f22a86ac89d4620d0b301e2cf989c7a546"
    PLAYERBOTS_DIFF_SHA = "9e7037aa42c99e995b76983815620d7d61f942584395ce4e63bb327afde5fee5"
if BATCH in ("r27", "r28", "r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk27"
    BINARY_SHA = "aa3706a436c3f909d1c76e23d1a15e75b36607c41430b1d798a02f196c7721c1"
    PLAYERBOTS_DIFF_SHA = "63ca4f0bd8f410da06f1406d485f2ce9fc1cfaece9b1592a384216e92458b69f"
if BATCH in ("r29", "r30", "r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk29"
    BINARY_SHA = "7c53539ce0ce4b732f4a34d3f19b5526499e20faa93728ebbae7a3f63eefea09"
    PLAYERBOTS_DIFF_SHA = "22d4af04b2901467e06f35dfdb29d9c3f1f446ac696c0e9137e1902b32429238"
if BATCH in ("r31", "r32", "r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    BINARY = CORE / "var/bin/ws-hol-risk29"
    BINARY_SHA = "7c53539ce0ce4b732f4a34d3f19b5526499e20faa93728ebbae7a3f63eefea09"
    PLAYERBOTS_DIFF_SHA = "84d6f56f6d7ddf44240865b26dfe7566a2598028a75da5c1a82f63b352cdb6d7"
if BATCH in ("r33", "cross33", "r34", "cross34", "r35", "r36", "cross35"):
    CORE_DIFF_FILES = {"src/server/game/Movement/MovementGenerators/PathGenerator.cpp"}
    CORE_DIFF_SHA = "575bc637e7063657bf9e8e8cb8b08840670285831362a9f1123b264247e3865b"
    BINARY = CORE / "var/bin/ws-hol-risk33"
    BINARY_SHA = "069bb04994010ebd62282a6fad14189051ab7e3bce23e45dbe595eb0fea23e42"
    PLAYERBOTS_DIFF_SHA = "16909f3259270000e539c8509027c8c3be3faaf5dfcd5e3166109eee16ba3126"
if BATCH in ("r34", "cross34", "r35", "r36", "cross35"):
    CORE_DIFF_FILES = {"src/server/game/Movement/MovementGenerators/PathGenerator.cpp"}
    CORE_DIFF_SHA = "575bc637e7063657bf9e8e8cb8b08840670285831362a9f1123b264247e3865b"
    BINARY = CORE / "var/bin/ws-hol-risk34"
    BINARY_SHA = "ca5789681ecd3e164477a7a0b31a5b12745cd55c7a0ea162a6d1213df460be82"
    PLAYERBOTS_DIFF_SHA = "a891e0be3a32473913daddc1f301b4da6c2f33db1bb93892e8eef5a3941317bf"
if BATCH in ("r35", "r36", "cross35"):
    CORE_DIFF_FILES = {"src/server/game/Movement/MovementGenerators/PathGenerator.cpp"}
    CORE_DIFF_SHA = "575bc637e7063657bf9e8e8cb8b08840670285831362a9f1123b264247e3865b"
    BINARY = CORE / "var/bin/ws-hol-risk35"
    BINARY_SHA = "8d00303e579996c5b5d8dfd78d7d260e8283914eb9da492e7bfb92f79939d9c2"
    PLAYERBOTS_DIFF_SHA = "22ddc8e8bc2ad55930a59cbc344c43fc311260a7bcac8301e2943ca317f2c344"
PB = CORE / "env/dist/etc/modules/playerbots.conf"



def now():
    return datetime.datetime.now(ZoneInfo("Asia/Shanghai")).isoformat()


def save(name, value):
    dest = OUT / name
    tmp = dest.with_suffix(".swap")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(dest)
    mirror()


def mirror():
    for f in OUT.rglob("*"):
        if f.is_file() and not any(f.match(p) for p in BIG):
            d = GIT_OUT / f.relative_to(OUT)
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, d)


def conf(n):
    return (CORE / "env/dist/etc" / (f"realm{n}" if n > 1 else "")) / "worldserver.conf"


def cwd(n):
    return CORE / f"var/realm{n}" if n > 1 else CORE


def owners(port="8085,45000-45007"):  # home-mbp realm 1 listens on its own conf port 8085
    p = subprocess.run(["lsof", "-t", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN"],
                       capture_output=True, text=True, timeout=20)
    assert p.returncode in (0, 1) and not p.stderr, "Port ownership query failed"
    return p.stdout.split()


def repository_state():
    """Core, playerbots and raidtest clean at the baseline heads."""
    result = {}
    for name, path in [("management", ROOT), ("core", CORE),
                       ("playerbots", CORE / "modules/mod-playerbots"),
                       ("raidtest", CORE / "modules/mod-raidtest")]:
        def git(*args, repo=path):
            return subprocess.check_output(["git", *args], cwd=repo, text=True).rstrip("\n")
        result[name] = dict(branch=git("branch", "--show-current"), head=git("rev-parse", "HEAD"),
                            status=git("status", "--short").splitlines())
        if name == "management":
            continue
        assert result[name]["head"].startswith(HEADS[name]), (name, result[name]["head"])
        tracked = {line[3:] for line in result[name]["status"] if not line.startswith("??")}
        assert tracked == {"playerbots": PLAYERBOTS_DIFF_FILES, "raidtest": RAIDTEST_DIFF_FILES,
                           "core": CORE_DIFF_FILES}.get(name, set()), (name, tracked)
        diff = subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=path)
        (OUT / f"{name}-full.diff").write_bytes(diff)
        result[name]["diff_sha256"] = hashlib.sha256(diff).hexdigest()
        if name == "playerbots":
            assert result[name]["diff_sha256"] == PLAYERBOTS_DIFF_SHA, "playerbots source differs from the binary's"
        if name == "raidtest":
            assert result[name]["diff_sha256"] == RAIDTEST_DIFF_SHA, "raidtest source differs from the binary's"
        if name == "core":
            assert result[name]["diff_sha256"] == CORE_DIFF_SHA, "core source differs from the binary's"
    return result


def reset_budget(realm, minimum, allow_stale=False):
    row = query("SELECT resettime,UNIX_TIMESTAMP(),FROM_UNIXTIME(resettime),NOW() "
                f"FROM instance_reset WHERE mapid={dungeon(realm)[1]} AND difficulty=1", realm).strip().split("\t")
    assert len(row) == 4, "Reset query shape differs"
    remaining = int(row[0])-int(row[1])
    assert remaining >= minimum or (allow_stale and remaining <= 0), "Insufficient reset budget; no dispatch"
    return dict(realm=realm, row=row, remaining_seconds=int(row[0])-int(row[1]), required_seconds=minimum)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--plan", required=True)  # read above into PLAN
    parser.add_argument("--batch", required=True)
    args = parser.parse_args()
    expected = {}
    for n in REALMS:
        route = CORE / "modules/mod-playerbots/data/dungeon-routes" / dungeon(n)[2]
        expected[str(route.relative_to(ROOT))] = sha(route)
    for n in REALMS:
        expected[str((conf(n).parent / "modules/playerbots.conf").relative_to(ROOT))] = sha(conf(n).parent / "modules/playerbots.conf")
    assert sha(BINARY) == BINARY_SHA
    scenarios = {}
    for n in REALMS:
        scenario, map_id, _, prep_x, kill = dungeon(n)[:5]
        scene = conf(n).parent / f"modules/mod-raidtest-scenario-{scenario}.conf"
        text = scene.read_text()
        assert f"PreparationX = {prep_x}" in text and "DungeonDifficulty = heroic" in text and kill in text
        assert f'RosterFile = "{ROSTERS[PLAN[n]]}"' in text and f"MapId = {map_id}" in text
        scenarios[str(scene.relative_to(ROOT))] = sha(scene)
        assert re.search(r"^Playerbots.PerfMonEnabled\s*=\s*0\s*$",
                         (conf(n).parent / "modules/playerbots.conf").read_text(), re.M)
    for key in set(PLAN.values()):  # one scenario file per dungeon, the same on every realm that runs it
        assert len({h for p, h in scenarios.items() if f"-{DUNGEONS[key][0]}.conf" in p}) == 1, key
    assert all((conf(n).parent / "modules/playerbots.conf").resolve() == PB.resolve() for n in REALMS)
    assert re.search(rb"^Playerbots.CombatReactDelayWithoutMaster = 100$", PB.read_bytes(), re.M)
    assert re.search(rb"^Playerbots.DynamicReactDelay = 0$", PB.read_bytes(), re.M)
    expected.update(scenarios)
    for name in {ROSTERS[key] for key in PLAN.values()}:
        roster = CORE / "env/dist/etc/modules" / name
        expected[str(roster.relative_to(ROOT))] = sha(roster)
    assert not owners(), "An existing realm owns a port"
    counts = unfinished()
    assert len(counts) == 8 and not any(counts.values()), counts
    account = query("SELECT CURRENT_USER()").strip()
    assert account == "codex_ro@127.0.0.1"
    # A reset time already past is stale (no server ran across it); startup rolls it forward and the per-dispatch
    # check below (>=4200 s) still guards each slot.
    reset_checks = {n: reset_budget(n, dungeon(n)[5], allow_stale=True) for n in REALMS}
    save("initial-reset-checks.json", reset_checks)
    repos = repository_state()
    save("preflight.json", dict(at=now(), frozen_inputs=len(expected), unfinished=counts, listeners=[],
                                read_only_database_account=account, repositories=repos,
                                binary_sha256=sha(BINARY), scenario_sha256=scenarios))
    print(f"PREFLIGHT PASSED: {PLAN}, inputs frozen, eight databases idle", flush=True)
    if not args.run:
        return
    assert not list(OUT.glob("realm*/request.json")), "This batch has already dispatched; do not repeat"
    PRIVATE = Path(tempfile.mkdtemp(dir="/private/tmp", prefix="hol-ro-"))
    assert PRIVATE.stat().st_mode & 0o777 == 0o700
    original = {n: conf(n).read_bytes() for n in REALMS}
    pb_original = PB.read_bytes()
    pb_run = pb_original  # the live default is the batch's setting: nothing to switch
    pmon_original = {}
    logger = (EVIDENCE / "nexus644-1120/logger.txt").read_bytes()
    (OUT / "logger.txt").write_bytes(logger)
    traced = {n: original[n] + b"\n" + logger for n in REALMS}
    for n in REALMS:
        dest = OUT / f"realm{n}"
        dest.mkdir(exist_ok=True)
        backup = PRIVATE / f"{OUT.name}-realm{n}.conf"
        assert not backup.exists()
        backup.write_bytes(original[n])
        backup.chmod(0o600)
        pmon = cwd(n) / "pmon_total.json"
        pmon_original[n] = dict(exists=pmon.exists(), sha256=sha(pmon) if pmon.exists() else None)
        if pmon.exists():
            shutil.copy2(pmon, PRIVATE / f"{OUT.name}-realm{n}-pmon.json")
        os.mkfifo(PRIVATE / f"{OUT.name}-realm{n}.fifo", 0o600)
    save("inputs.json", dict(at=now(), plan=PLAN, sha256=expected, binary=str(BINARY.relative_to(ROOT)),
                             repositories=repos, controller_sha256=sha(__file__), plan_sha256=sha(BASE / "PLAN.md"),
                             runtime_world_config_sha256={n: hashlib.sha256(traced[n]).hexdigest() for n in REALMS},
                             original_pmon=pmon_original, private_directory=str(PRIVATE),
                             react=100, playerbots_conf_sha256=dict(
                                 original=hashlib.sha256(pb_original).hexdigest(),
                                 run=hashlib.sha256(pb_run).hexdigest())))
    children, runs = {}, []
    caffeine = None
    began = time.time()

    def send(n, command):
        assert "\n" not in command
        fd = os.open(PRIVATE / f"{OUT.name}-realm{n}.fifo", os.O_WRONLY | os.O_NONBLOCK)
        try:
            os.write(fd, (command + "\n").encode())
        finally:
            os.close(fd)
        with (OUT / "commands.jsonl").open("a") as stream:
            stream.write(json.dumps(dict(at=now(), realm=n, command=command)) + "\n")

    def restore(n):
        assert conf(n).read_bytes() == traced[n], "World config changed externally; private backup retained"
        conf(n).write_bytes(original[n])
        pmon = cwd(n) / "pmon_total.json"
        if pmon_original[n]["exists"]:
            shutil.copy2(PRIVATE / f"{OUT.name}-realm{n}-pmon.json", pmon)
        elif pmon.exists():
            pmon.unlink()

    try:
        caffeine = subprocess.Popen(["caffeinate", "-ims"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        PB.write_bytes(pb_run)
        for n in REALMS:
            assert PB.read_bytes() == pb_run, "playerbots.conf changed externally"
            assert conf(n).read_bytes() == original[n]
            conf(n).write_bytes(traced[n])
            relay = subprocess.Popen(["python3", "-u", str(ROOT / "scripts/fifo_relay.py"),
                                      str(PRIVATE / f"{OUT.name}-realm{n}.fifo")], stdout=subprocess.PIPE)
            with (OUT / f"realm{n}/runtime.txt").open("wb") as runtime:
                server = subprocess.Popen([str(BINARY), "-c", str(conf(n))], cwd=cwd(n), stdin=relay.stdout,
                                          stdout=runtime, stderr=subprocess.STDOUT)
            relay.stdout.close()
            children[n] = (server, relay)
            save("owned-processes.json", dict(at=now(), caffeinate=caffeine.pid,
                                               realms={k: dict(worldserver=a.pid, relay=b.pid)
                                                       for k, (a, b) in children.items()}))
            for _ in range(150):
                assert server.poll() is None, f"Realm {n} server exited on startup"
                port = owners("8085" if n == 1 else str(44999 + n))
                if port:
                    assert port == [str(server.pid)], "Unexpected port owner"
                    break
                time.sleep(2)
            else:
                raise RuntimeError(f"Realm {n} startup timeout")
            assert int(query("SELECT COUNT(*) FROM raidtest_runs WHERE finished_at IS NULL", n)) == 0
            save(f"realm{n}/dispatch-reset-check.json", reset_budget(n, dungeon(n)[6]))
            SCENARIO = dungeon(n)[0]
            previous = int(query("SELECT COALESCE(MAX(id),0) FROM raidtest_runs", n))
            send(n, "raidtest status")
            send(n, "raidtest scenario show " + SCENARIO)
            send(n, "playerbots pmon toggle")
            send(n, "playerbots pmon reset")
            request = dict(at=now(), scenario=SCENARIO, attempts=1, previous_max_run_id=previous)
            save(f"realm{n}/request.json", request)
            send(n, "raidtest run " + SCENARIO + " --attempts 1")
            for _ in range(90):
                row = query("SELECT r.id,r.started_at,a.id FROM raidtest_runs r JOIN raidtest_attempts a "
                            f"ON a.run_id=r.id WHERE r.id>{previous} AND r.scenario_key='{SCENARIO}' "
                            "ORDER BY r.id DESC LIMIT 1", n).rstrip("\n")
                if row:
                    break
                assert server.poll() is None
                time.sleep(1)
            else:
                raise RuntimeError(f"Realm {n} request did not register; never redispatch")
            run_id, start, attempt_id = row.split("\t")
            runs.append(dict(realm=n, run=int(run_id), attempt=int(attempt_id), started_at=start,
                             scenario=SCENARIO,
                             react_conf_sha256=sha(PB), closed=False))
            save("runs.json", runs)
            print("QUEUED", json.dumps(runs[-1]), flush=True)
        assert PB.read_bytes() == pb_run, "playerbots.conf changed externally"
        PB.write_bytes(pb_original)
        last_report = 0
        while not all(r["closed"] for r in runs):
            for r in runs:
                if r["closed"]:
                    continue
                n, run_id, attempt = r["realm"], r["run"], r["attempt"]
                server, relay = children[n]
                row = query("SELECT r.id,r.finished_at,a.id,a.result,a.duration_ms,a.deaths,COALESCE(a.notes,'') "
                            "FROM raidtest_runs r JOIN raidtest_attempts a ON a.run_id=r.id "
                            f"WHERE r.id={run_id} AND a.id={attempt}", n).rstrip("\n")
                parts = row.split("\t", 6)
                assert len(parts) == 7, "Terminal query shape differs"
                if parts[1] == "NULL":
                    assert server.poll() is None, f"Realm {n} exited with an unfinished run"
                    continue
                r.update(closed=True, finished_at=parts[1], terminal_row=row)
                save(f"realm{n}/terminal.json", r)
                (OUT / f"realm{n}/terminal.tsv").write_text(row + "\n")
                save("runs.json", runs)
                send(n, "playerbots pmon stack")
                send(n, "playerbots pmon toggle")
                time.sleep(2)
                send(n, "server exit")
                server.wait(timeout=90)
                if relay.poll() is None:
                    relay.terminate()
                relay.wait(timeout=15)
                dest = OUT / f"realm{n}"
                # Server.log carries core diagnostics (LOG_ERROR "server"); the next start overwrites it.
                for name in ["Playerbots.log", "Server.log", "TribunalTaunt.log", "TribunalGaze.log",
                             "TribunalCleave.log", "KrystallusProbe.log"]:
                    path = cwd(n) / name
                    if path.exists() and path.stat().st_mtime >= began:
                        with path.open("rb") as src, gzip.open(dest / (path.stem + ".txt.gz"), "wb") as dst:
                            shutil.copyfileobj(src, dst)
                pmon = cwd(n) / "pmon_total.json"
                if pmon.exists():
                    shutil.copy2(pmon, dest / "pmon.json")
                events = query("SELECT rel_ms,event_type,source_guid,target_guid,spell_id,actor_entry,value,detail "
                               f"FROM raidtest_events WHERE attempt_id={attempt} ORDER BY rel_ms,id", n)
                with gzip.open(dest / "events.tsv.gz", "wt") as stream:
                    stream.write(events)
                roster_dir = dest / "rosters"
                roster_dir.mkdir(exist_ok=True)
                for path in (cwd(n) / "raidtest-rosters").glob(f"run-{run_id}-attempt-1-slot-*.tsv"):
                    shutil.copy2(path, roster_dir / path.name)
                restore(n)
                save(f"realm{n}/archived.json", dict(at=now(), restored=True, processes_exited=True))
                print("CLOSED", n, row, flush=True)
            if time.monotonic() - last_report >= 60:
                progress = []
                for r in runs:
                    if r["closed"]:
                        continue
                    latest = query("SELECT rel_ms,detail FROM raidtest_events "
                                   f"WHERE attempt_id={r['attempt']} AND detail LIKE 'route_progress:%' "
                                   "ORDER BY id DESC LIMIT 1", r["realm"]).strip()
                    progress.append(dict(realm=r["realm"], latest=latest))
                save("latest.json", dict(at=now(), runs=runs, progress=progress))
                print("PROGRESS", json.dumps(progress), flush=True)
                last_report = time.monotonic()
            if not all(r["closed"] for r in runs):
                time.sleep(10)
    except BaseException as exc:
        save("monitoring-error.json", dict(at=now(), reason=str(exc), live_runs_preserved=True))
        raise
    finally:
        if PB.read_bytes() == pb_run:
            PB.write_bytes(pb_original)
        for n, (server, relay) in children.items():
            if server.poll() is not None:
                if relay.poll() is None:
                    relay.terminate()
                    relay.wait(timeout=15)
                if conf(n).read_bytes() == traced[n]:
                    restore(n)
        if caffeine and all(server.poll() is not None for server, _ in children.values()):
            caffeine.terminate()
            caffeine.wait(timeout=15)
    assert len(runs) == len(REALMS) and all(r["closed"] for r in runs)
    assert all(sha(ROOT / p) == h for p, h in expected.items()), "Inputs drifted"
    counts = unfinished()
    assert not any(counts.values()) and not owners()
    assert all(p.poll() is not None for pair in children.values() for p in pair)
    assert all((not (cwd(n) / "pmon_total.json").exists() if not pmon_original[n]["exists"]
                else sha(cwd(n) / "pmon_total.json") == pmon_original[n]["sha256"]) for n in REALMS)
    save("closure.json", dict(at=now(), unfinished=counts, listeners=[], configs_restored=True,
                               pmon_restored=True, frozen_inputs_unchanged=len(expected),
                               owned_processes_absent=True, dispatched_runs=len(runs)))
    print("ALL CLOSED", flush=True)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir="/private/tmp", prefix="hol-db-") as tmp:
        os.environ["WOW335_MYSQL_RO_DEFAULTS"] = shutil.copy(Path.home() / ".config/wow335/mysql-ro.cnf", tmp)
        main()
