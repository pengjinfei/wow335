"""Replay archived run2506 trash combat; no database, server or configuration writes."""

import collections
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import struct
import subprocess

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
PARTY = {1146: "tank", 1147: "priest", 1148: "rogue", 1149: "mage", 1150: "shaman"}
OFFSET = 14360
START, END = 840360, 901355
inputs = {}


def read(path):
    data = path.read_bytes()
    inputs[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


def fields(text):
    return dict(re.findall(r"(\w+)=([^\s]+)", text))


def write_json(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def total(rows, key):
    result = collections.Counter()
    for row in rows:
        result[str(row[key])] += row["value"]
    return dict(result)


def main():
    rows = []
    for number, text in enumerate(gzip.decompress(read(RUN / "events.tsv.gz")).decode().splitlines(), 1):
        parts = text.split("\t", 7)
        assert len(parts) == 8, number
        ms, kind, source, target, spell, entry, value, detail = parts
        rows.append(dict(line=number, ms=int(ms), kind=kind, source=int(source), target=int(target),
                         spell=int(spell), entry=int(entry), value=int(value), detail=detail, raw=text))
    assert all(a["ms"] <= b["ms"] for a, b in zip(rows, rows[1:], strict=False))
    assert len(rows) == 25969
    terminal = read(RUN / "terminal.tsv").decode().rstrip("\n").split("\t", 6)
    assert terminal[:5] == ["2506", "2026-11-12 17:56:16", "1788429729", "wipe", "901354"]
    offsets = collections.Counter(int(m[1]) - r["ms"] for r in rows
                                  if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r["detail"])))
    assert offsets.most_common(1)[0][0] == OFFSET and set(offsets) <= {14359, 14360, 14361}
    frozen_record = json.loads(read(RUN / "frozen-inputs.json"))
    frozen = frozen_record["sha256"] | frozen_record["baseline_config_sha256"]
    assert len(frozen) == frozen_record["input_count"] == 72
    assert all(hashlib.sha256((ROOT / p).read_bytes()).hexdigest() == sha for p, sha in frozen.items())
    repositories = {}
    for name, relative, head in [
        ("core", "azerothcore-wotlk", "162f697b64e4cd17097218a99d9157072407809e"),
        ("playerbots", "azerothcore-wotlk/modules/mod-playerbots", "33d334a0dd15410c238d8df993d1e9bdc091d3ab"),
        ("raidtest", "azerothcore-wotlk/modules/mod-raidtest", "cfc87ac1c3560877b6826d67fb2aca4a6c3315ef")]:
        repo = ROOT / relative
        assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip() == head
        assert subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=repo) == read(
            RUN / f"{name}-full.diff")
        repositories[name] = dict(head=head, tracked_diff_matches_run_archive=True)

    route = ROOT / "azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/599-halls-of-stone.route"
    packs = {}
    for line in read(route).decode().splitlines():
        if not line.startswith(("pack ", "boss ")):
            continue
        for spawn in fields(line)["spawns"].split(","):
            packs[int(spawn)] = dict(along=int(line.split()[1]), definition=line)
    late = [r for r in rows if START <= r["ms"] <= END]
    engages = []
    for row in late:
        if not row["detail"].startswith("creature_engage:"):
            continue
        info = fields(row["detail"])
        spawn = int(info["spawn_id"])
        summoner = re.search(r"summoner=.*?Entry: (\d+)\s+Low: (\d+)", row["detail"])
        engages.append(dict(ms=row["ms"], guid=row["source"], entry=row["entry"], spawn_id=spawn,
                            initial_target=row["target"], victim_distance=float(info["victim_dist"]),
                            route_pack=packs.get(spawn), position=info["pos"], native_line=row["line"],
                            summoner_guid=int(summoner[2]) if summoner else None))
    initial = [e for e in engages if e["ms"] == START]
    second = [e for e in engages if e["ms"] == 847837]
    assert {e["guid"] for e in initial} == {109, 117, 122}
    assert {e["route_pack"]["along"] for e in initial} == {146}
    assert {e["guid"] for e in second} == {108, 116, 121}
    assert {e["initial_target"] for e in second} == {1148}
    assert {e["route_pack"]["along"] for e in second} == {96}
    assert not any(r["kind"] == "damage" and r["target"] in {108, 116, 121}
                   and r["ms"] < 847837 for r in rows)
    incoming = [r for r in late if r["kind"] == "damage" and r["target"] in PARTY]
    healing = [r for r in late if r["detail"].startswith("heal:") and r["target"] in PARTY]
    outgoing = [r for r in late if r["kind"] == "damage" and r["source"] in PARTY
                and r["target"] not in PARTY]
    creatures = []
    for engage in engages:
        guid = engage["guid"]
        if any(x["guid"] == guid for x in creatures):
            continue
        damage = [r for r in incoming if r["source"] == guid]
        positive = [r for r in damage if r["value"] > 0]
        dealt_to = [r for r in outgoing if r["target"] == guid]
        creatures.append(dict(**engage, damage_to_party=sum(r["value"] for r in damage),
                              recipients=total(damage, "target"), spells=total(damage, "spell"),
                              first_positive_ms=positive[0]["ms"] if positive else None,
                              last_positive_ms=positive[-1]["ms"] if positive else None,
                              party_damage_received=sum(r["value"] for r in dealt_to),
                              last_party_damage_ms=dealt_to[-1]["ms"] if dealt_to else None))

    windows = []
    for start, end, label in [(START, 847837, "first_three"), (847837, 867459, "second_group_to_shaman_death"),
                              (866228, 867459, "after_group_heal_to_shaman_death"),
                              (873425, 881530, "tank_heal_gap_before_shield"),
                              (881531, 886165, "after_last_tank_heal_to_tank_death")]:
        damage = [r for r in incoming if start <= r["ms"] < end]
        heals = [r for r in healing if start <= r["ms"] < end]
        windows.append(dict(label=label, start_inclusive=start, end_exclusive=end,
                            damage_by_receiver=total(damage, "target"),
                            priest_heal_by_receiver=total([r for r in heals if r["source"] == 1147], "target"),
                            other_heal_by_receiver=total([r for r in heals if r["source"] != 1147], "target"),
                            positive_damage_sources=sorted({r["source"] for r in damage if r["value"] > 0})))
    burst = [r for r in incoming if 866228 < r["ms"] < 867459 and r["target"] == 1150]
    assert [(r["ms"], r["source"], r["value"]) for r in burst] == [
        (866653, 116, 2759), (867396, 108, 1667), (867458, 109, 1987)]
    assert sum(r["value"] for r in burst) == 6413
    assert not any(r["target"] == 1150 and 866228 < r["ms"] < 867459 for r in healing)
    tank_heals = [r for r in healing if r["source"] == 1147 and r["target"] == 1146 and r["ms"] < 886164]
    assert tank_heals[-2]["ms"] == 873424 and tank_heals[-1]["ms"] == 881530
    assert not windows[-1]["priest_heal_by_receiver"].get("1146")

    history = collections.defaultdict(dict)
    poses = collections.defaultdict(dict)
    geometry = []
    for row in late:
        if row["detail"].startswith(("heal_actions:", "tank_actions:")):
            tag, index, text = row["detail"].split(":", 2)
            history[row["ms"], tag][int(index)] = text
        elif row["detail"].startswith("pos:") and row["source"] in PARTY:
            poses[row["ms"]][row["source"]] = tuple(map(float, row["detail"][4:].split(",")))
    for (ms, tag), chunks in history.items():
        assert sorted(chunks) == list(range(len(chunks))), (ms, tag)
    (HERE / "action-history.tsv").write_text("rel_ms\ttag\tchanged_history\n" + "".join(
        f"{ms}\t{tag}\t{''.join(chunks[i] for i in sorted(chunks))}\n"
        for (ms, tag), chunks in sorted(history.items())))
    for ms, positions in sorted(poses.items()):
        if 1146 in positions and 1147 in positions:
            geometry.append(dict(ms=ms, priest=positions[1147], tank=positions[1146],
                                 distance_3d=round(math.dist(positions[1147], positions[1146]), 3)))
    write_json("geometry.json", geometry)
    tank_targets = [r for r in late if r["detail"].startswith("tank_state:") and r["ms"] < 886164]
    (HERE / "tank-targets.tsv").write_text("native_line\trel_ms\tai_target\tdetail\n" + "".join(
        f"{r['line']}\t{r['ms']}\t{r['target']}\t{r['detail']}\n" for r in tank_targets))

    traces = []
    taunt_lines = gzip.decompress(read(RUN / "TribunalTaunt.txt.gz")).decode().splitlines()
    for n, line in enumerate(taunt_lines, 1):
        clock = re.search(r"app_ms=(\d+)", line)
        if not clock or not START <= int(clock[1]) - OFFSET <= END:
            continue
        if ("tribunal-taunt-cast " in line and 864000 <= int(clock[1]) - OFFSET <= 868000
                or "tribunal-heal-reach " in line or "Low: 1147" in line):
            traces.append(dict(log="TribunalTaunt.txt.gz", line=n, rel_ms=int(clock[1]) - OFFSET, text=line))
    reach = [r for r in traces if "tribunal-heal-reach " in r["text"] and r["rel_ms"] < 886164]
    assert len(reach) == 1 and reach[0]["rel_ms"] == 880889 and "los=false" in reach[0]["text"]
    assert "range=11.00" in reach[0]["text"] and "moved=true" in reach[0]["text"]
    ready = [r for r in traces if "spell=31789 target=1150 possible=true" in r["text"]]
    assert len(ready) == 1 and ready[0]["rel_ms"] == 867294
    player_lines = gzip.decompress(read(RUN / "Playerbots.txt.gz")).decode().splitlines()
    anchors = [(n, int(m[1]) - OFFSET) for n, line in enumerate(player_lines, 1)
               if (m := re.search(r"app_ms=(\d+)", line))]
    # Untimestamped cast failures get surrounding log clock bounds, never an invented exact timestamp.
    before, after = {}, {}
    clock = None
    anchor_map = dict(anchors)
    for n in range(1, len(player_lines) + 1):
        clock = anchor_map.get(n, clock)
        before[n] = clock
    clock = None
    for n in range(len(player_lines), 0, -1):
        clock = anchor_map.get(n, clock)
        after[n] = clock
    failures, yields = [], []
    for n, line in enumerate(player_lines, 1):
        upper = after[n] if after[n] is not None else END
        if ("cast-vs-move bot=Jeisdebnfive" in line and before[n] is not None
                and START <= before[n] <= upper <= END):
            yields.append(dict(line=n, lower_ms=before[n], upper_ms=upper, text=line,
                               upper_bound_source="log_clock" if after[n] is not None else "attempt_terminal"))
        if ("bot name: Jeisdebnfive" in line and "CanCastSpell Check Failed." in line
                and before[n] is not None and after[n] is not None
                and START <= before[n] <= after[n] <= 886164):
            info = re.search(r"target name: (.*?), spellid: (\d+).*result: (\d+)", line)
            assert info
            failures.append(dict(line=n, lower_ms=before[n], upper_ms=after[n], target=info[1],
                                 spell=int(info[2]), result=int(info[3]), text=line))
    (HERE / "log-evidence.txt").write_text("".join(
        f"{r['log']}:{r['line']} rel_ms~{r['rel_ms']} {r['text']}\n" for r in traces) + "".join(
        f"Playerbots.txt.gz:{r['line']} rel_ms in [{r['lower_ms']},{r['upper_ms']}] {r['text']}\n"
        for r in failures + yields))
    late_yield = [r for r in yields if r["lower_ms"] >= 887000 and "spell=5019 (Shoot)" in r["text"]]
    assert len(late_yield) == 1
    assert "issuer=reach party member to heal intent=1 result=yield" in late_yield[0]["text"]
    stopped_duplicates = [r for r in traces if "action='reach party member to heal'" in r["text"]
                          and "result=duplicate_destination" in r["text"] and "moving=false" in r["text"]]
    assert [r["rel_ms"] for r in stopped_duplicates] == [895661, 896304, 896947]
    config = read(ROOT / "azerothcore-wotlk/env/dist/etc/modules/playerbots.conf").decode()
    max_wait = int(re.search(r"^Playerbots.MaxWaitForMove\s*=\s*(\d+)", config, re.MULTILINE)[1])
    assert max_wait == 5000
    for row in stopped_duplicates:
        info = fields(row["text"])
        age = int(info["app_ms"]) - int(info["last_ms"])
        assert age < max_wait and info["last_wait_ms"] == info["wait_remaining_ms"] == "0"
        assert info["generator"] == "0"
        assert math.dist(tuple(map(float, info["destination"].split(","))),
                         tuple(map(float, info["last_destination"].split(",")))) <= 0.01
        row["previous_dispatch_age_ms"] = age
    first_death = [r for r in rows if 401000 <= r["ms"] <= 401163
                   and r["target"] == 1150 and r["kind"] == "damage"]
    assert sum(r["value"] for r in first_death) == 12959
    write_json("separate-first-death.json", first_death)
    read(RUN / "run.json")
    read(RUN / "roster-audit.json")
    source_paths = [
        "modules/mod-playerbots/src/Ai/Base/Actions/ReachTargetActions.cpp",
        "modules/mod-playerbots/src/Ai/Base/Actions/MovementActions.cpp",
        "modules/mod-playerbots/src/Ai/Base/Value/PartyMemberToHeal.cpp",
        "modules/mod-playerbots/src/Ai/Base/Value/PartyMemberValue.cpp",
        "modules/mod-playerbots/src/Ai/Base/Value/PartyMemberValue.h",
        "modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp",
        "modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSValueContext.h",
        "modules/mod-playerbots/src/Bot/PlayerbotAI.cpp",
        "modules/mod-raidtest/src/Observer/AttemptObserver.cpp",
        "modules/mod-raidtest/src/Observer/CombatEventBus.cpp",
        "src/server/shared/SharedDefines.h", "src/server/shared/DataStores/DBCStructure.h"]
    for source in source_paths:
        read(ROOT / "azerothcore-wotlk" / source)
    spell_data = read(ROOT / "data/world/dbc/Spell.dbc")
    magic, count, columns, size, _ = struct.unpack_from("<4s4I", spell_data)
    assert magic == b"WDBC" and size == columns * 4
    strings = spell_data[20 + count * size:]
    spell_ids = {59035, 59026, 59152, 15801, 35010, 48066, 48071, 48072, 53007, 26889, 51723}
    spells = {}
    for record in struct.iter_unpack(f"<{columns}I", spell_data[20:20 + count * size]):
        if record[0] in spell_ids:
            spells[record[0]] = next(strings[o:].split(b"\0", 1)[0].decode()
                                     for o in record[136:152] if o)
    assert len(spells) == len(spell_ids)
    interesting = [r for r in late if r in incoming or r in healing or r["detail"].startswith("creature_engage:")
                   or r["kind"] == "death" or r["kind"] == "spell" and r["spell"] in spell_ids | {62124, 31789, 31790}]
    (HERE / "timeline.tsv").write_text("native_line\trel_ms\tevent\tsource\ttarget\tspell\tentry\tvalue\tdetail\n"
                                       + "".join(f"{r['line']}\t{r['raw']}\n" for r in interesting))
    write_json("analysis.json", dict(run=2506, event_count=len(rows), offset_ms=OFFSET,
                                     clock_error_ms=2, window=[START, END], engagements=engages, creatures=creatures,
                                     windows=windows, spells=spells, cast_check_failures=failures,
                                     cast_movement_yields=yields, stopped_duplicate_rejections=stopped_duplicates,
                                     max_wait_for_move_ms=max_wait,
                                     cast_failure_results=dict(collections.Counter(r["result"] for r in failures)),
                                     priest_cast_cancellations=[r for r in late if r["source"] == 1147
                                                               and r["detail"].startswith("cast_cancel:")],
                                     deaths=[r for r in rows if r["kind"] == "death"],
                                     tank_heal_gap_ms=881530-873424, last_tank_heal_ms=881530,
                                     last_tank_heal_to_death_ms=886164-881530,
                                     rd_ready_before_shaman_death_ms=867459-ready[0]["rel_ms"],
                                     tank_target_sample_counts=dict(collections.Counter(
                                         r["target"] for r in tank_targets)),
                                     repositories=repositories,
                                     frozen_inputs_unchanged=len(frozen), limitations=[
                                         "Engaged count is not a simultaneous living-enemy census.",
                                         "No damage before engage does not exclude unrecorded pet/totem threat.",
                                         "Damage may include overkill; healing excludes absorbs and overheal.",
                                         "mt=1 is a cached value resolution, not a direct healing LOS observation.",
                                         "One los=false frame does not prove sustained LOS failure or target choice.",
                                         "NPC deaths are filtered; last damage does not prove a kill."]))
    read(Path(__file__))
    write_json("inputs.json", inputs)
    print(json.dumps(dict(run=2506, frozen_inputs=72, late_static_engages=sum(e["spawn_id"] > 0 for e in engages),
                          second_group_delay_ms=7477, burst_damage=6413, tank_heal_gap_ms=8106,
                          cast_failure_results=dict(collections.Counter(r["result"] for r in failures)))))


if __name__ == "__main__":
    main()
