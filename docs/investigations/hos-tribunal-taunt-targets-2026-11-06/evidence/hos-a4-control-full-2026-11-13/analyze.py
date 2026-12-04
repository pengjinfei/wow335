"""Summarize closed original-entry slots from archives without querying or changing the game."""

import collections
import gzip
import hashlib
import json
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
REFERENCE = HERE.parent / "tribunal-healer-smash-2026-11-12/brann-checkpoint"
AUDIT = runpy.run_path(str(ROOT / "scripts/audit_roster_snapshots.py"))["audit"]
BOSSES = {27977: "Krystallus", 27975: "Maiden", 27978: "Sjonnir"}
inputs = {}


def read(path):
    data = path.read_bytes()
    inputs[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


def event(text, number):
    parts = text.rstrip("\n").split("\t", 7)
    assert len(parts) == 8, (number, len(parts))
    ms, kind, source, target, spell, entry, value, detail = parts
    return dict(line=number, ms=int(ms), kind=kind, source=int(source), target=int(target),
                spell=int(spell), entry=int(entry), value=int(value), detail=detail)


def fields(text):
    return dict(re.findall(r"(\w+)=([^\s]+)", text))


def guid_low(text):
    return int(re.search(r"Low: (\d+)$", text)[1])


def total(rows, key):
    counter = collections.Counter()
    for row in rows:
        counter[str(row[key])] += row["value"]
    return dict(counter)


def latest_before(rows, ms, source, prefix):
    return next((r for r in reversed(rows) if r["ms"] <= ms and r["source"] == source
                 and r["detail"].startswith(prefix)), None)


def main():
    runs = json.loads(read(HERE / "runs.json"))
    expected = {r["spec"]: r["fingerprint"] for r in json.loads(
        read(REFERENCE / "roster-audit.json"))["snapshots"]}
    results = []
    for run in runs:
        dest = HERE / f"realm{run['realm']}"
        if not (dest / "archived.json").exists():
            continue
        rosters = [AUDIT(path) for path in sorted((dest / "rosters").glob("*.tsv"))]
        assert len(rosters) == 5 and all(not r["errors"] and r["fingerprint"] == expected[r["spec"]]
                                         for r in rosters)
        party = {guid_low(r["guid"]): r["spec"] for r in rosters}
        assert len(party) == 5
        healer = next(g for g, spec in party.items() if "priest" in spec)
        tank = next(g for g, spec in party.items() if "prot" in spec)
        for roster in rosters:
            path = Path(roster["file"])
            values = dict(line.split("\t") for line in read(path).decode().splitlines() if line.count("\t") == 1)
            assert values["effective_cheats"] == "0"
        rows = [event(line, i) for i, line in enumerate(gzip.decompress(
            read(dest / "events.tsv.gz")).decode().splitlines(), 1)]
        assert rows and all(a["ms"] <= b["ms"] for a, b in zip(rows, rows[1:], strict=False))
        terminal = read(dest / "terminal.tsv").decode().rstrip("\n").split("\t", 6)
        assert len(terminal) == 7 and int(terminal[0]) == run["run"] and int(terminal[2]) == run["attempt"]
        deaths = [r for r in rows if r["kind"] == "death" and r["source"] in party]
        assert len({r["source"] for r in deaths}) == int(terminal[5])
        routes = [r for r in rows if r["detail"].startswith("route_progress:")]
        assert routes and float(fields(routes[0]["detail"])["along"]) < 100
        offsets = collections.Counter(int(m[1])-r["ms"] for r in rows
                                      if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r["detail"])))
        offset = offsets.most_common(1)[0][0] if offsets else None
        after_return, exit_evidence = None, None
        log_path = dest / "Playerbots.txt.gz"
        if log_path.exists() and offset is not None:
            lines = gzip.decompress(read(log_path)).decode(errors="replace").splitlines()
            anchor = [(i, int(m[1])-offset) for i, line in enumerate(lines, 1)
                      if (m := re.search(r"app_ms=(\d+)", line))]
            gossip = next((i for i, line in enumerate(lines, 1) if "gossip item=39 Brann" in line), None)
            if gossip:
                before = next((ms for i, ms in reversed(anchor) if i < gossip), None)
                after = next((ms for i, ms in anchor if i > gossip), None)
                exit_evidence = dict(log_line=gossip, lower_ms=before, upper_ms=after,
                                     kind="Gossip invocation only; acceptance unmeasured")
                if before is not None and after is not None and before <= after:
                    after_return = after + 2
        entries = {r["source"]: r["entry"] for r in rows if r["entry"] > 0 and r["source"] not in party}
        damage = [r for r in rows if r["kind"] == "damage" and r["target"] in party]
        heals = [r for r in rows if r["detail"].startswith("heal:")]
        death_review = []
        for death in deaths:
            ms, victim = death["ms"], death["source"]
            hurt = [r for r in damage if ms-10000 <= r["ms"] <= ms and r["target"] == victim]
            restored = [r for r in heals if ms-10000 <= r["ms"] <= ms and r["target"] == victim]
            route = next((r for r in reversed(routes) if r["ms"] <= ms), None)
            killer_entry = entries.get(death["target"])
            recent_boss_entries = sorted({r["entry"] for r in damage
                                          if ms-20000 <= r["ms"] <= ms and r["entry"] in BOSSES})
            if killer_entry in BOSSES:
                phase = BOSSES[killer_entry]
            elif killer_entry in {27983, 27984, 27985, 28265}:
                phase = "Tribunal/adds"
            else:
                phase = "trash_or_other"
            review = dict(death=death, role=party[victim], killer_entry=killer_entry, phase_by_killer=phase,
                          killer_party_role=party.get(death["target"]),
                          recent_boss_activity=[BOSSES[e] for e in recent_boss_entries],
                          route_sample=route, damage_before_10s=hurt, heal_before_10s=restored,
                          incoming_by_source=total(hurt, "source"), incoming_by_spell=total(hurt, "spell"),
                          actual_heal_total=sum(r["value"] for r in restored),
                          resource=latest_before(rows, ms, victim, "resource:"),
                          healer_resource=latest_before(rows, ms, healer, "resource:"))
            if route:
                review["route_sample_age_ms"] = ms-route["ms"]
            death_review.append(review)
        (dest / "death-review.json").write_text(json.dumps(death_review, ensure_ascii=False, indent=2) + "\n")
        pack_rows = []
        for row in rows:
            if not row["detail"].startswith("creature_engage:"):
                continue
            info = fields(row["detail"])
            spawn = int(info.get("spawn_id", 0))
            if spawn not in {126687, 126700, 126705, 126690, 126701, 126707, 126735, 126734,
                             126715, 126716, 126694, 126711, 126712, 126688, 126689, 126706}:
                continue
            guid = row["source"]
            to_party = [r for r in damage if r["source"] == guid and r["value"] > 0]
            from_party = [r for r in rows if r["kind"] == "damage" and r["source"] in party
                          and r["target"] == guid and r["value"] > 0]
            pack_rows.append(dict(engage=row, spawn_id=spawn, initial_target_role=party.get(row["target"]),
                                  first_damage_to_party_ms=to_party[0]["ms"] if to_party else None,
                                  last_damage_to_party_ms=to_party[-1]["ms"] if to_party else None,
                                  last_damage_from_party_ms=from_party[-1]["ms"] if from_party else None,
                                  damage_to_party_after_return=sum(r["value"] for r in to_party
                                                                  if after_return is not None
                                                                  and r["ms"] >= after_return)))
        (dest / "early-pack-review.json").write_text(json.dumps(pack_rows, ensure_ascii=False, indent=2) + "\n")
        tank_heals = [r for r in heals if r["source"] == healer and r["target"] == tank]
        gaps = [dict(from_ms=a["ms"], to_ms=b["ms"], gap_ms=b["ms"]-a["ms"]) for a, b in
                zip(tank_heals, tank_heals[1:], strict=False)]
        # Gaps may include travel and drinking; preserve intervals instead of calling every gap a healing stall.
        (dest / "tank-heal-gaps.json").write_text(json.dumps(gaps, indent=2) + "\n")
        guards = [r for r in rows if r["entry"] == 27983 and r["detail"].startswith("tribunal_add_spawn:")]
        assert len(guards) in (0, 33) and len({r["source"] for r in guards}) == len(guards)
        add_deaths = [r for r in rows if r["detail"] == "tribunal_add_death"]
        last_add_death = max((r["ms"] for r in add_deaths), default=None)
        wave_review = []
        for wave in (7, 8, 10):
            if not guards:
                break
            start = guards[(wave-1)*3]["ms"]
            end = guards[wave*3]["ms"]
            wave_review.append(dict(wave=wave, start_ms=start, next_guardian_batch_ms=end,
                                    guardians=[r["source"] for r in guards[(wave-1)*3:wave*3]],
                                    party_deaths=[r for r in deaths if start <= r["ms"] < end]))
        tribunal = dict(guardians=len(guards), first_guardian_ms=guards[0]["ms"] if guards else None,
                        last_guardian_ms=guards[-1]["ms"] if guards else None,
                        last_add_death_ms=last_add_death, waves=wave_review,
                        party_deaths_in_add_combat=[r for r in deaths if guards and last_add_death is not None
                                                   and guards[0]["ms"] <= r["ms"] <= last_add_death])
        boss_damage = {}
        for entry, name in BOSSES.items():
            boss_guids = {g for g, e in entries.items() if e == entry}
            hurt = [r for r in damage if r["entry"] == entry]
            dealt = [r for r in rows if r["kind"] == "damage" and r["source"] in party
                     and r["target"] in boss_guids]
            boss_damage[name] = dict(guids=sorted(boss_guids), damage_to_party=total(hurt, "target"),
                                     damage_to_party_by_spell=total(hurt, "spell"),
                                     party_damage_to_boss=sum(r["value"] for r in dealt),
                                     first_party_damage_ms=dealt[0]["ms"] if dealt else None,
                                     last_party_damage_ms=dealt[-1]["ms"] if dealt else None)
        pmon = json.loads(read(dest / "pmon.json")) if (dest / "pmon.json").exists() else None
        result = dict(**run, result=terminal[3], duration_ms=int(terminal[4]), distinct_deaths=int(terminal[5]),
                      death_events=len(deaths), notes=terminal[6], party=party, event_count=len(rows),
                      first_route=routes[0], final_route=routes[-1], first_death=death_review[0] if deaths else None,
                      boss_damage=boss_damage, early_pack_events=len(pack_rows),
                      early_pack_damage_after_return=sum(r["damage_to_party_after_return"] for r in pack_rows
                                                         if r["spawn_id"] != 126734),
                      forward_giant_damage_after_return=sum(r["damage_to_party_after_return"] for r in pack_rows
                                                            if r["spawn_id"] == 126734),
                      conservative_post_exit_ms=after_return, exit_evidence=exit_evidence,
                      max_native_event_gap_ms=max(b["ms"]-a["ms"] for a, b in zip(rows, rows[1:], strict=False)),
                      clock_offsets=dict(offsets), roster_match=True, effective_cheats=0, tribunal=tribunal,
                      full_tick_count=pmon.get("fullTickCount") if pmon else None)
        (dest / "analysis.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        results.append(result)
    read(Path(__file__))
    summary = dict(scenario="heroic-hos-run-h5g", slots=5, registered=len(runs), archived=len(results),
                   complete=len(results) == 5, kills=sum(r["result"] == "kill" for r in results),
                   results=results,
                   interpretation="Independent retained-A4 control; never merge with C1 1/5, B3 3/5, "
                                  "historical 4/5, or checkpoints.")
    power = json.loads(read(HERE / "system-sleep-audit.json"))
    transitions = power["sleep_wake_darkwake"]
    summary["environment_review"] = dict(
        power_transitions=transitions, clean_power_window=not transitions,
        strict_clean_cohort_accepted=not transitions,
        interpretation="Keep raw outcomes; a power transition disqualifies the clean-control claim. "
                       "Native event gaps alone do not prove identical execution conditions.")
    (HERE / "analysis.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    (HERE / "analysis-inputs.json").write_text(json.dumps(inputs, indent=2) + "\n")
    print(json.dumps(dict(archived=len(results), slots=5, kills=summary["kills"],
                          outcomes=[dict(realm=r["realm"], result=r["result"], duration_ms=r["duration_ms"],
                                         death_events=r["death_events"]) for r in results])))


if __name__ == "__main__":
    assert event("1\tstate\t1\t0\t0\t0\t0\t\n", 1)["detail"] == ""
    assert fields("route_progress:along=16 alive=5/5")["along"] == "16"
    assert guid_low("GUID Full: 0x0000000000000475 Type: Player Low: 1141") == 1141
    main()
