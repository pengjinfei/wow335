#!/usr/bin/env python3
"""One table of every member death of a batch, to be filled in before anyone calls the batch a plateau.

For each realm dir (a batch dir is expanded to its realm*/ dirs) every member death gets a row: run, time, victim,
the nearest route item to where the victim died, and the wipe_trace summary (damage split by source, who closed the
gap). The full wipe_trace of each death follows the table. Two columns are left TODO for the analyst:
  first deviation   the first link of the causal chain where the bot did not do what a player would;
  handling          the fix, or why it is not fixed - "unavoidable" only with mechanism evidence
                    (script, Spell.dbc, core source: "证据: ..."), never from aggregate counts.
--replay writes a replay page per run with deaths into <batch>/replay/ and links each row to its death second;
--shots also screenshots each death 3 s before (headless Chrome) next to the page, to be looked at.
--check DEATHS.md exits 1 while any row is TODO or calls a death unavoidable without "证据".

usage: deathtable.py <batch or realm dir>... [--names ro.cnf] [--out DEATHS.md] [--replay] [--shots]
       deathtable.py --check DEATHS.md
"""
import argparse
import collections
import math
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import replay  # noqa: E402
import wipe_trace  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TODO = "TODO"
UNAVOIDABLE = re.compile(r"躲不掉|不可避免|unavoidable", re.I)


def realm_dirs(paths):
    out = []
    for p in map(Path, paths):
        subs = sorted(d for d in p.glob("realm*") if (d / "events.tsv.gz").exists())
        out += subs if subs else ([p] if (p / "events.tsv.gz").exists() else [])
    return out


def nearest_item(route, x, y):
    best = None
    for kind, along, ix, iy, _iz, _r, comment in route["items"]:
        d = math.hypot(ix - x, iy - y)
        if best is None or d < best[0]:
            best = (d, f"{kind} {along:g} {comment}".strip())
    return f"{best[1]} ({best[0]:.0f} yd)" if best else "-"


def deaths_of(run, names_cnf):
    """[(t_ms, victim label, item, summary lines, full trace lines)] for one realm dir."""
    events_file = run / "events.tsv.gz"
    specs = replay.load_specs(run)
    data = replay.build(events_file, specs)
    if not data["deaths"]:
        return []
    tanks = collections.Counter(e[2] for e in data["events"] if e[1] == "tstate")
    tank = tanks.most_common(1)[0][0] if tanks else ""
    dbc = replay.ROOT / "data/world/dbc/Spell.dbc"
    dbc_bytes = dbc.read_bytes() if dbc.exists() else b""
    spells = replay.spell_names(dbc_bytes, set(data["spellIds"]))
    data["periodic"], data["area"] = wipe_trace.spell_kinds(dbc_bytes, set(data["spellIds"]))
    names = replay.creature_names(names_cnf, data["entries"])[0] if names_cnf else {}
    routes = sorted((replay.ROOT / "azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes").glob(
        f"{data['map']}-*.route"))
    route = replay.load_route(routes[0]) if routes else {"items": []}

    def label(guid):
        return f"{specs.get(guid) or 'member'}:{guid}" if guid in data["pos"] else (guid or "-")

    out = []
    for t, who in data["deaths"]:
        lines = wipe_trace.trace(data, who, t, 15000, 10, tank, names, spells, label)
        summary = [ln.strip() for ln in lines if ln.strip().startswith(("damage in window", "gap "))]
        p = wipe_trace.at(data["pos"].get(who, []), t)
        item = nearest_item(route, p[1], p[2]) if p else "-"
        out.append((t, label(who), item, summary, lines))
    return out


def page_and_shot(run, deaths, names_cnf, batch_out, shots):
    pages = batch_out / "replay"
    pages.mkdir(exist_ok=True)
    page = pages / f"{run.parent.name}-{run.name}.html"
    cmd = [sys.executable, str(Path(__file__).parent / "replay.py"), str(run), "-o", str(page)]
    if names_cnf:
        cmd += ["--names", names_cnf]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    links = {}
    for t, *_ in deaths:
        sec = max(0, int(t / 1000) - 3)
        links[t] = f"replay/{page.name}#t={sec}"
        if shots and Path(CHROME).exists():
            png = pages / f"{page.stem}-{sec}.png"
            subprocess.run([CHROME, "--headless=new", f"--user-data-dir={pages / '.chrome'}",
                            "--enable-unsafe-swiftshader", "--use-angle=swiftshader", "--window-size=1700,1000",
                            "--virtual-time-budget=25000", f"--screenshot={png}", f"file://{page.resolve()}#t={sec}"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
            links[t] += f" ([截图](replay/{png.name}))"
    return links


def check(path):
    bad = []
    for n, line in enumerate(Path(path).read_text().splitlines(), 1):
        if not line.startswith("| ") or line.startswith("| #") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        deviation, handling = cells[-2], cells[-1]
        if TODO in (deviation, handling):
            bad.append(f"line {n}: {TODO}")
        elif UNAVOIDABLE.search(handling) and "证据" not in handling:
            bad.append(f"line {n}: unavoidable without 证据")
    print("\n".join(bad) if bad else "all deaths have a first deviation and a handling")
    return 1 if bad else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("runs", nargs="*")
    p.add_argument("--names", default=os.environ.get("WOW335_MYSQL_RO_DEFAULTS"))
    p.add_argument("--out", help="default: DEATHS.md in the first path given")
    p.add_argument("--replay", action="store_true")
    p.add_argument("--shots", action="store_true", help="with --replay: screenshot each death")
    p.add_argument("--check", metavar="DEATHS.md")
    a = p.parse_args()
    if a.check:
        sys.exit(check(a.check))
    runs = realm_dirs(a.runs)
    if not runs:
        p.error("no realm dirs with events.tsv.gz")
    out = Path(a.out) if a.out else Path(a.runs[0]) / "DEATHS.md"
    rows, details = [], []
    for run in runs:
        deaths = deaths_of(run, a.names)
        links = page_and_shot(run, deaths, a.names, out.parent, a.shots) if deaths and a.replay else {}
        for t, who, item, summary, lines in deaths:
            n = len(rows) + 1
            when = f"{int(t / 1000)} s ({int(t / 60000)}:{int(t / 1000) % 60:02d})"
            rows.append(f"| {n} | {run.parent.name}/{run.name} | {when} | {who} | {item} | "
                        f"{'<br>'.join(summary).replace('|', '/')} | {links.get(t, '-')} | {TODO} | {TODO} |")
            details.append(f"### {n}. {run.parent.name}/{run.name} {when} {who}\n\n```\n" + "\n".join(lines)
                           + "\n```\n")
    text = [f"# 死亡表：{', '.join(a.runs)}", "",
            f"{len(runs)} 场，{len(rows)} 次死亡。最后两列填完（`deathtable.py --check {out.name}` 通过）之前，"
            "不能宣布进展停滞、建议收尾或只报汇总数字。判“躲不掉”必须写“证据: 脚本/Spell.dbc/核心源码”。", "",
            "| # | 场次 | 时刻 | 死者 | 最近路线条目 | 倒推摘要 | 回放 | 第一偏离 | 处理（修法，或不修的机制证据） |",
            "|---|---|---|---|---|---|---|---|---|", *rows, "", "## 逐次倒推", "", *details]
    out.write_text("\n".join(text) + "\n")
    print(f"{out}: {len(runs)} runs, {len(rows)} deaths")


if __name__ == "__main__":
    main()
