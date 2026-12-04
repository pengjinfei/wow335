"""Compare all five archived runs without touching the server, database or frozen cohort outputs."""

import collections
import bisect
import gzip
import hashlib
import json
from pathlib import Path
import re
import runpy
import struct

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
COHORT = HERE.parent / "hos-original-full-2026-11-13"
INPUTS = {}


def read(path):
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


def load_helpers(path):
    read(path)
    return runpy.run_path(str(path))


read(ROOT / "scripts/audit_roster_snapshots.py")
EVENT = load_helpers(COHORT / "analyze.py")["event"]
FIELDS = load_helpers(HERE.parent / "tribunal-gaze-movement-2026-11-11/analyze.py")["fields"]


def guid(text):
    if text in ("none", "0"):
        return 0
    return int(text) if text.isdigit() else int(re.search(r"Low: (\d+)", text)[1])


def first(rows):
    return min(rows, key=lambda r: r["ms"], default=None)


def total_by_spell(rows):
    counter = collections.Counter()
    for row in rows:
        counter[row["spell"]] += row["value"]
    return dict(counter)


def trace_rows(data, offset, filename):
    result = []
    for number, line in enumerate(data.decode(errors="replace").splitlines(), 1):
        if not (m := re.search(r"app_ms=(\d+)", line)):
            continue
        result.append(dict(ms=int(m[1])-offset, file=filename, line=number,
                           tag=line.split()[0], fields=FIELDS(line), raw=line))
    return result


def analyze(realm):
    folder = COHORT / f"realm{realm}"
    old = json.loads(read(folder / "analysis.json"))
    party = {int(k): v for k, v in old["party"].items()}
    tank = next(g for g, role in party.items() if "prot" in role)
    mage = next(g for g, role in party.items() if "mage" in role)
    events = [EVENT(line, i) for i, line in enumerate(
        gzip.decompress(read(folder / "events.tsv.gz")).decode().splitlines(), 1)]
    offsets = collections.Counter(int(m[1])-r["ms"] for r in events
                                  if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r["detail"])))
    offset = offsets.most_common(1)[0][0]
    tolerance = max(abs(n-offset) for n in offsets)
    assert tolerance <= 3 and events == sorted(events, key=lambda r: r["ms"])
    traces = trace_rows(gzip.decompress(read(folder / "TribunalTaunt.txt.gz")), offset, "TribunalTaunt.txt.gz")
    player_data = gzip.decompress(read(folder / "Playerbots.txt.gz"))
    player = trace_rows(player_data, offset, "Playerbots.txt.gz")
    names = {r["fields"]["bot"]: guid(r["fields"]["guid"]) for r in traces if r["tag"] == "tribunal-move"}
    assert set(names.values()) == set(party)
    spawns = [r for r in events if r["entry"] == 27983 and r["detail"].startswith("tribunal_add_spawn:")]
    assert len(spawns) == len({r["source"] for r in spawns})
    mage_death = first([r for r in events if r["kind"] == "death" and r["source"] == mage
                        and r["ms"] > spawns[0]["ms"]])
    before_loss = mage_death["ms"] if mage_death else events[-1]["ms"]
    action_window = []
    if realm in (2, 4):
        window_start = {2: 1759275, 4: 1707845}[realm]
        anchors = [(r["line"], r["ms"]) for r in player]
        anchor_lines = [number for number, _ in anchors]
        for number, line in enumerate(player_data.decode(errors="replace").splitlines(), 1):
            k = bisect.bisect_left(anchor_lines, number)
            if not (k and k < len(anchors) and window_start <= anchors[k-1][1] <= before_loss):
                continue
            if any(name in line for name, g in names.items() if g in (tank, mage)) and any(
                    token in line for token in ("A:", "PUSH:hand of reckoning", "T:lose aggro")):
                action_window.append(dict(line=number, time_bracket_ms=[anchors[k-1][1], anchors[k][1]], raw=line))
    wave_times = []
    for spawn in spawns:
        if not wave_times or spawn["ms"]-wave_times[-1] > 1000:
            wave_times.append(spawn["ms"])
    guard_reports = []
    for spawn in spawns:
        guard, start = spawn["source"], spawn["ms"]
        death = first([r for r in events if r["source"] == guard and r["entry"] == 27983
                       and r["detail"].startswith("tribunal_add_death:") and r["ms"] >= start])
        end = death["ms"] if death else events[-1]["ms"]
        native = [r for r in events if start <= r["ms"] <= end and
                  (r["source"] == guard or r["target"] == guard)]
        assert all(r["entry"] in (0, 27983) for r in native if r["source"] == guard)
        observations = []
        selected = []
        for row in traces:
            if not start-tolerance <= row["ms"] <= end+tolerance:
                continue
            f, tag = row["fields"], row["tag"]
            key = {"tribunal-taunt-candidate": "guard", "tribunal-rd-prehit": "guard",
                   "tribunal-handoff-guard": "guard", "tribunal-consecration-enemy": "enemy"}.get(tag)
            if not key or guid(f[key]) != guard:
                continue
            selected.append(row)
            if tag != "tribunal-rd-prehit":
                observations.append(dict(ms=row["ms"], victim=guid(f["victim"]),
                                         kind=tag, trace_line=row["line"]))
        for row in native:
            if row["source"] == guard and row["detail"].startswith("creature_engage:"):
                observations.append(dict(ms=row["ms"], victim=row["target"], kind="engage", native_line=row["line"]))
            if row["source"] == guard and row["kind"] == "damage" and row["spell"] == 0 and row["value"] > 0:
                observations.append(dict(ms=row["ms"], victim=row["target"], kind="positive_melee",
                                         native_line=row["line"]))
        observations.sort(key=lambda r: r["ms"])
        candidates = [r for r in selected if r["tag"] == "tribunal-taunt-candidate"]
        taunts = [r for r in native if r["kind"] == "spell" and r["source"] == tank
                  and r["target"] == guard and r["spell"] in (31790, 62124) and "miss=0 " in r["detail"]]
        damage = [r for r in native if r["kind"] == "damage" and r["target"] == guard and r["value"] > 0]
        tank_damage = [r for r in damage if r["source"] == tank]
        melee = [r for r in native if r["kind"] == "damage" and r["source"] == guard
                 and r["spell"] == 0 and r["value"] > 0 and r["target"] in party]
        handoff = [r for r in player if r["tag"] == "tribunal-protector-handoff"
                   and guid(r["fields"]["protector"]) == guard and start <= r["ms"] <= end]
        for row in handoff:
            row["bot_guid"] = names[row["fields"]["bot"]]
        confirmations = []
        for row in handoff:
            if row["fields"].get("state") != "confirmed" or row["ms"] > before_loss:
                continue
            back = first([o for o in observations if row["ms"]+tolerance < o["ms"] <=
                          min(row["ms"]+8000, before_loss) and o["victim"] in party and o["victim"] != tank])
            confirmations.append(dict(confirmation=row, first_teammate_within_8s=back))
        hor_checks = []
        for hit in taunts:
            if hit["spell"] != 62124:
                continue
            decision = first([r for r in traces if r["tag"] == "tribunal-taunt-cast"
                              and r["fields"]["spell"] == "62124" and guid(r["fields"]["target"]) == guard
                              and r["fields"]["possible"] == "true" and abs(r["ms"]-hit["ms"]) <= tolerance+2])
            frames = [r for r in selected if decision and r["tag"] != "tribunal-rd-prehit"
                      and 0 <= int(decision["fields"]["app_ms"])-int(r["fields"]["app_ms"]) <= 2]
            victims = {guid(r["fields"]["victim"]) for r in frames}
            extra_damage = [r for r in native if r["source"] == tank and r["target"] == guard
                            and r["kind"] == "damage" and r["spell"] == 67485
                            and abs(r["ms"]-hit["ms"]) <= 3]
            cooldown = first([r for r in traces if r["tag"] == "tribunal-taunt-cast"
                              and r["fields"]["spell"] == "31789" and hit["ms"]+tolerance < r["ms"] <=
                              hit["ms"]+1500 and int(r["fields"]["hor_cd_ms"]) > 0])
            classification = ("observed_already_on_tank" if victims == {tank} else
                              "observed_off_tank" if victims and tank not in victims else "unresolved")
            if classification == "observed_already_on_tank":
                assert not extra_damage
                assert not any(r["kind"] == "spell" and r["source"] == tank and r["target"] == guard
                               and r["spell"] == 67485 and abs(r["ms"]-hit["ms"]) <= 3 for r in native)
            hor_checks.append(dict(hit=hit, decision=decision, victim_frames=frames, classification=classification,
                                   direct_67485_damage=extra_damage, next_live_cooldown=cooldown))
        contacts = []
        for hit in taunts:
            limit = min(hit["ms"]+8000, end, before_loss)
            if hit["ms"] > before_loss:
                continue
            later = [r for r in observations if hit["ms"]+tolerance < r["ms"] <= limit]
            on_tank = first([r for r in later if r["victim"] == tank])
            back = first([r for r in later if on_tank and r["ms"] > on_tank["ms"]+tolerance
                          and r["victim"] in party and r["victim"] != tank])
            contacts.append(dict(hit=hit, first_observed_tank=on_tank, first_observed_teammate_after_tank=back,
                                 damage_until_back=total_by_spell([r for r in tank_damage
                                                                 if hit["ms"] <= r["ms"] <=
                                                                 (back["ms"] if back else limit)])))
        lead_end = min(start+12000, before_loss, end)

        def cut(rows, lower=start, upper=lead_end):
            return [r for r in rows if lower <= r["ms"] <= upper]

        guard_reports.append(dict(
            guard=guard, wave=1+min(range(len(wave_times)), key=lambda i: abs(wave_times[i]-start)),
            spawn=spawn, death=death, window_12s_end_ms=lead_end,
            spawned_before_first_tribunal_mage_death=start < before_loss,
            first_candidate=first(candidates),
            first_listed=first([r for r in candidates if r["fields"]["listed"] == "true"]),
            first_eligible=first([r for r in candidates if r["fields"]["gate"] == "eligible"]),
            first_taunt=first(taunts), first_tank_damage=first(tank_damage),
            first_teammate_melee=first([r for r in melee if r["target"] != tank]),
            lead_tank_damage_by_spell=total_by_spell(cut(tank_damage)),
            lead_mage_damage_by_spell=total_by_spell(cut([r for r in damage if r["source"] == mage])),
            lead_melee_damage_by_role=dict(collections.Counter({role: sum(r["value"] for r in cut(melee)
                                                                                       if r["target"] == g)
                                                              for g, role in party.items()})),
            handoff=handoff, confirmations=confirmations, hor_checks=hor_checks,
            contacts=contacts, observations=observations, trace=selected, native=native))
    assert len(guard_reports) == len(spawns)
    return dict(realm=realm, run=old["run"], result=old["result"], party=party, mage_death=mage_death,
                clock_offsets=dict(offsets), app_minus_rel_ms=offset, max_observed_clock_deviation_ms=tolerance,
                guards=guard_reports, unclocked_action_window=action_window)


def selfcheck(reports):
    def get(realm, guard):
        return next(r for r in reports[realm-1]["guards"] if r["guard"] == guard)
    a, b = get(4, 284), get(2, 314)
    assert (a["spawn"]["ms"], a["first_taunt"]["ms"], reports[3]["mage_death"]["ms"]) == (
        1707845, 1709279, 1709283)
    assert not a["lead_tank_damage_by_spell"]
    assert b["first_taunt"]["ms"] == 1761715
    assert b["lead_tank_damage_by_spell"] == {48819: 2250, 0: 337}
    assert any(c["first_observed_teammate_after_tank"] for c in b["contacts"])
    assert b["hor_checks"][0]["classification"] == "observed_already_on_tank"
    assert b["hor_checks"][0]["next_live_cooldown"]
    assert guid("GUID Full: 0xf130006d4f00011c Type: Creature Entry: 27983  Low: 284") == 284
    assert FIELDS("test action='reach melee' guard=2")["action"] == "reach melee"


def source_audit():
    module = "azerothcore-wotlk/modules/mod-playerbots/src/"
    sources = {
        module+"Ai/Class/Paladin/Actions/PaladinActions.h": ["class CastHandOfReckoningAction"],
        module+"Ai/Class/Paladin/Actions/PaladinActions.cpp": ["bool CastHandOfReckoningAction::isPossible()"],
        module+"Ai/Class/Paladin/PaladinAiObjectContext.cpp": ['creators["hand of reckoning"]'],
        module+"Ai/Class/Paladin/Strategy/TankPaladinStrategy.cpp": ['creators["taunt spell"]', '"lose aggro"'],
        module+"Ai/Class/Paladin/Strategy/GenericPaladinStrategyActionNodeFactory.h": [
            "static ActionNode* hand_of_reckoning"],
        module+"Ai/Class/Paladin/Strategy/PaladinPullStrategy.cpp": [
            "std::string PaladinPullStrategy::GetPullActionName() const"],
        module+"Ai/Base/Actions/GenericSpellActions.cpp": ["bool CastSpellAction::isUseful()"],
        module+"Ai/Base/Trigger/GenericTriggers.cpp": ["bool LoseAggroTrigger::IsActive()"],
        module+"Ai/Base/Value/AttackerCountValues.cpp": ["bool HasAggroValue::Calculate()"],
        module+"Ai/Base/Value/AttackerCountValues.h": ["class HasAggroValue"],
        module+"Bot/Engine/Value/Value.h": ["    CalculatedValue(PlayerbotAI* botAI"],
        module+"Bot/Engine/Engine.cpp": ["        else if (action->isUseful())"],
        module+"Ai/Dungeon/HoS/HoSActions.cpp": ["        bool const allOnTank ="],
        "azerothcore-wotlk/src/server/game/Spells/SpellEffects.cpp": ["void Spell::EffectTaunt("],
        "azerothcore-wotlk/src/server/shared/SharedDefines.h": ["    SPELL_CAST_OK = 255"],
    }
    snippets = []
    for path, needles in sources.items():
        lines = read(ROOT/path).decode().splitlines()
        for needle in needles:
            index = next(i for i, line in enumerate(lines) if needle in line)
            snippets.append(dict(path=path, start_line=index+1, needle=needle,
                                 text="\n".join(lines[index:index+60])))
    def dbc(name, ids, fmt=None):
        data = read(ROOT/"data/world/dbc"/name)
        magic, count, columns, size, _ = struct.unpack_from("<4s4I", data)
        assert magic == b"WDBC"
        return {r[0]: r for r in struct.iter_unpack(fmt or f"<{columns}I", data[20:20+count*size]) if r[0] in ids}

    spells = dbc("Spell.dbc", {31790, 62124})
    durations = dbc("SpellDuration.dbc", {r[40] for r in spells.values()}, "<I3i")
    duration_ms = {spell: durations[row[40]][1] for spell, row in spells.items()}
    assert duration_ms == {31790: 3000, 62124: 3000}
    (HERE/"source-review.json").write_text(json.dumps(dict(snippets=snippets, dbc_duration_ms=duration_ms),
                                                    ensure_ascii=False, indent=2)+"\n")


def main():
    reports = [analyze(n) for n in range(1, 6)]
    selfcheck(reports)
    source_audit()
    summary = []
    for report in reports:
        guards = [g for g in report["guards"] if g["spawned_before_first_tribunal_mage_death"]]
        contacts = [c for g in guards for c in g["contacts"]]
        hor = [c for g in report["guards"] for c in g["hor_checks"]]
        confirms = [c for g in guards for c in g["confirmations"]]
        summary.append(dict(realm=report["realm"], run=report["run"], result=report["result"],
                            first_tribunal_mage_death_ms=report["mage_death"]["ms"] if report["mage_death"] else None,
                            total_spawned_guards=len(report["guards"]), guards_before_mage_loss=len(guards),
                            full_run_hor_by_victim=dict(collections.Counter(c["classification"] for c in hor)),
                            handoff_confirmation_rows_before_mage_loss=len(confirms),
                            confirmations_with_teammate_victim_within_8s=sum(
                                c["first_teammate_within_8s"] is not None for c in confirms),
                            taunt_hits_before_mage_loss=len(contacts),
                            taunts_with_observed_tank_then_teammate_in_8s=sum(
                                c["first_observed_teammate_after_tank"] is not None for c in contacts),
                            guard_taunt_reversions_in_8s=sorted({g["guard"] for g in guards
                                                               if any(c["first_observed_teammate_after_tank"]
                                                                      for c in g["contacts"])})))
    (HERE / "guard-chains.json.gz").write_bytes(gzip.compress(
        json.dumps(reports, ensure_ascii=False, indent=2).encode(), mtime=0))
    (HERE / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2)+"\n")
    hor = [dict(realm=r["realm"], run=r["run"], guard=g["guard"], wave=g["wave"], **c)
           for r in reports for g in r["guards"] for c in g["hor_checks"]]
    assert len(hor) == 44 and sum(c["classification"] == "observed_already_on_tank" for c in hor) == 9
    assert all(c["next_live_cooldown"] for c in hor if c["classification"] == "observed_already_on_tank")
    (HERE / "hor-review.json").write_text(json.dumps(hor, ensure_ascii=False, indent=2)+"\n")
    waves = [dict(realm=r["realm"], run=r["run"], result=r["result"],
                  guards=[{key: value for key, value in g.items() if key not in
                           ("handoff", "confirmations", "hor_checks", "contacts", "observations", "trace", "native")}
                          for g in r["guards"] if g["wave"] in (2, 4)]) for r in reports]
    (HERE / "wave-comparison.json").write_text(json.dumps(waves, ensure_ascii=False, indent=2)+"\n")
    read(Path(__file__))
    (HERE / "inputs.json").write_text(json.dumps(INPUTS, ensure_ascii=False, indent=2)+"\n")
    (HERE / "selfcheck.json").write_text(json.dumps(dict(passed=True, realms=5,
        guards=sum(len(r["guards"]) for r in reports), native_regressions=["realm4/284", "realm2/314"],
        parser_sha256=INPUTS[str(Path(__file__).relative_to(ROOT))]), indent=2)+"\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
