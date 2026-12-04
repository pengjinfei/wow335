"""Replay nine archived protector batches; preserve clocks, actor identity and missing evidence."""

import bisect
import collections
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
COHORT = HERE.parent / "hos-pickup-original-full-2026-11-13"
INPUTS = {}


def read(path):
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


HELPER = HERE.parent / "tribunal-handoff-review-2026-11-13/replay.py"
helpers = runpy.run_path(str(HELPER))
read(HELPER)
for dependency in (HERE.parent / "hos-original-full-2026-11-13/analyze.py",
                   HERE.parent / "tribunal-gaze-movement-2026-11-11/analyze.py",
                   ROOT / "scripts/audit_roster_snapshots.py"):
    read(dependency)
event, fields, guid = (helpers[k] for k in ("EVENT", "FIELDS", "guid"))


def first(rows):
    return min(rows, key=lambda r: r["ms"], default=None)


def span(number, anchors):
    k = bisect.bisect_left(anchors, (number, -math.inf))
    return [anchors[k-1][1], anchors[k][1]] if 0 < k < len(anchors) else None


def save(name, value):
    text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    if name.endswith(".gz"):
        (HERE / name).write_bytes(gzip.compress(text.encode(), mtime=0))
    else:
        (HERE / name).write_text(text)


def pose(rows, actor, ms):
    sample = next((r for r in reversed(rows) if r["ms"] <= ms and r["source"] == actor
                   and r["detail"].startswith("pos:")), None)
    return dict(sample=sample, age_ms=ms-sample["ms"],
                xyz=list(map(float, sample["detail"][4:].split(",")))) if sample else None


def detail(data, actor):
    start = data["start_ms"]
    loss = next((r for r in data["losses"] if r["source"] == actor), None)
    end = loss["ms"] if loss else start+22000
    name = data["actor_names"][str(actor)]
    handoffs = [r for r in data["player_traces"] if start <= r["ms"] <= end
                and r["tag"] == "tribunal-protector-handoff" and r["fields"]["bot"] == name]
    actions = [r for r in data["actions_with_clock_brackets"] if r["actor"] == actor
               and start <= r["bracket_ms"][0] <= r["bracket_ms"][1] <= end
               and r["raw"].endswith(" A:tribunal bring protector to tank - OK")]
    launches = [r for r in handoffs if "path_length" in r["fields"]]
    first_melee = first([r for r in data["native"] if r["kind"] == "damage" and r["spell"] == 0
                        and r["source"] in data["guard_ids"] and r["target"] == actor and r["value"] > 0])
    before_hit = [r for r in data["guard_native_order"] if first_melee and r["source"] == actor
                  and r["kind"] == "damage" and r["value"] > 0
                  and (r["ms"], r["line"]) < (first_melee["ms"], first_melee["line"])]
    clocked_launch = next((r for r in launches), None)
    return dict(realm=data["realm"], wave=data["protector_batch"], actor=actor,
                role=data["party"][str(actor)], loss=loss, first_melee=first_melee,
                observed_damage_to_new_guards_before_first_melee=before_hit,
                wholly_bounded_handoff_OK=len(actions), handoff_OK_rows=actions,
                handoff_traces=handoffs, first_handoff_launch=clocked_launch,
                launch_before_loss_ms=end-clocked_launch["ms"] if loss and clocked_launch else None,
                cooldown_frames=[r for r in data["traces"] if r["tag"] == "tribunal-taunt-cast"
                                 and start <= r["ms"] <= end][-8:])


def main():
    summary = []
    cases, controls = [], []
    for realm in (1, 3, 5):
        folder = COHORT / f"realm{realm}"
        assert json.loads(read(folder / "terminal.json"))["closed"]
        metadata = json.loads(read(folder / "analysis.json"))
        party = {int(k): v for k, v in metadata["party"].items()}
        tank = next(g for g, role in party.items() if "prot" in role)
        healer = next(g for g, role in party.items() if "priest" in role)
        rows = [event(line, i) for i, line in enumerate(
            gzip.decompress(read(folder / "events.tsv.gz")).decode().splitlines(), 1)]
        assert all(a["ms"] <= b["ms"] for a, b in zip(rows, rows[1:], strict=False))
        offsets = collections.Counter(int(m[1])-r["ms"] for r in rows
                                      if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r["detail"])))
        offset = offsets.most_common(1)[0][0]
        deviation = max(abs(x-offset) for x in offsets)
        assert deviation <= 3
        trace = helpers["trace_rows"](gzip.decompress(read(folder / "TribunalTaunt.txt.gz")),
                                       offset, "TribunalTaunt.txt.gz")
        player_data = gzip.decompress(read(folder / "Playerbots.txt.gz"))
        player_traces = helpers["trace_rows"](player_data, offset, "Playerbots.txt.gz")
        lines = player_data.decode(errors="replace").splitlines()
        anchors = [(i, int(m[1])-offset) for i, line in enumerate(lines, 1)
                   if (m := re.search(r"app_ms=(\d+)", line))]
        names = {r["fields"]["bot"]: guid(r["fields"]["guid"]) for r in trace if r["tag"] == "tribunal-move"}
        assert set(names.values()) == set(party)
        action_rows = []
        for i, line in enumerate(lines, 1):
            name = line.split(" ", 1)[0]
            if name not in names or not any(x in line for x in (" A:", " PUSH:", " T:", "--- AI Tick ---")):
                continue
            bounds = span(i, anchors)
            if bounds and bounds[0] <= bounds[1]:
                action_rows.append(dict(line=i, actor=names[name], bracket_ms=bounds,
                                        width_ms=bounds[1]-bounds[0], raw=line))
        chains = json.loads(gzip.decompress(read(folder / "guard-chains.json.gz")))[0]
        assert chains["realm"] == realm and chains["run"] == metadata["run"]
        for wave in (7, 8, 10):
            guards = [g for g in chains["guards"] if g["wave"] == wave]
            assert len(guards) == 3
            guard_ids = {g["guard"] for g in guards}
            start = min(g["spawn"]["ms"] for g in guards)
            lower, upper = start-8000, start+22000
            native = [r for r in rows if lower <= r["ms"] <= upper]
            sampled = [r for r in trace if lower <= r["ms"] <= upper]
            sampled_player = [r for r in player_traces if lower <= r["ms"] <= upper]
            actions = [r for r in action_rows if r["bracket_ms"][0] <= upper and r["bracket_ms"][1] >= lower]
            resources = {g: next((r for r in reversed(rows) if r["ms"] <= start and r["source"] == g
                                  and r["detail"].startswith("resource:")), None) for g in party}
            living = [g for g, r in resources.items() if r and "alive=true" in r["detail"]]
            damage = [r for r in native if r["kind"] == "damage" and r["source"] in guard_ids and r["target"] in party]
            losses = [r for r in native if start <= r["ms"] and r["kind"] == "death" and r["source"] in party]
            first_hit = first([r for r in damage if r["spell"] == 0 and r["value"] > 0 and r["target"] != tank])
            per_guard = []
            for g in guards:
                candidates = [r for r in g["trace"] if r["tag"] == "tribunal-taunt-candidate"]
                first_current = first([r for r in candidates if guid(r["fields"]["current"]) == g["guard"]])
                first_los = first([r for r in candidates if r["fields"]["guard_los"] == "true"])
                visible_unlisted = [r for r in candidates if r["fields"]["guard_los"] == "true"
                                    and r["fields"]["listed"] == "false" and r["ms"] <= upper]
                per_guard.append(dict(guard=g["guard"], spawn=g["spawn"], first_candidate=g["first_candidate"],
                                      first_listed=g["first_listed"], first_guard_los_sample=first_los,
                                      first_current_sample=first_current, first_eligible_rd=g["first_eligible"],
                                      first_taunt=g["first_taunt"], first_tank_damage=g["first_tank_damage"],
                                      first_non_tank_melee=g["first_teammate_melee"],
                                      visible_but_unlisted_samples=visible_unlisted))
            points = []
            moments = sorted({start, *(r["ms"] for r in losses), *([first_hit["ms"]] if first_hit else [])})
            for ms in moments:
                positions = {g: pose(rows, g, ms) for g in party}
                tank_pos, healer_pos = positions[tank], positions[healer]
                points.append(dict(ms=ms, party=positions, pair_distances={str(g): dict(
                    to_tank=math.dist(p["xyz"], tank_pos["xyz"]) if p and tank_pos else None,
                    to_healer=math.dist(p["xyz"], healer_pos["xyz"]) if p and healer_pos else None)
                    for g, p in positions.items()}))
            guard_threat_order = [r for r in native if start <= r["ms"] and r["kind"] in ("damage", "spell") and
                                  (r["source"] in guard_ids or r["target"] in guard_ids)]
            result = dict(realm=realm, run=metadata["run"], protector_batch=wave, guard_ids=sorted(guard_ids),
                          start_ms=start, window_ms=[lower, upper], app_minus_rel_ms=offset,
                          max_clock_deviation_ms=deviation, party=party, living_at_spawn=living,
                          actor_names={g: name for name, g in names.items()},
                          resources_at_spawn=resources, first_non_tank_melee=first_hit, losses=losses,
                          guards=per_guard, position_samples=points, native=native, traces=sampled,
                          player_traces=sampled_player,
                          actions_with_clock_brackets=actions, guard_native_order=guard_threat_order,
                          limits=["Protector batch counts groups of three 27983 spawns, not all scripted enemy waves.",
                                  "Pose ages, trace throttling and action-clock brackets retain uncertainty.",
                                  "not_in_attackers is a cached value observation, not proof LOS alone excluded it.",
                                  "No continuous threat table, arbitrary LOS probe, or survival counterfactual."])
            save(f"realm{realm}-wave{wave}.json.gz", result)
            # Use the same JSON representation as a replay consumer (integer party keys become strings).
            view = json.loads(json.dumps(result))
            actor = {(1, 10): 1145, (3, 7): 1144, (5, 8): 1144}.get((realm, wave))
            if actor:
                cases.append(detail(view, actor))
            for ranged in (g for g, role in party.items() if role in ("mage_fire", "shaman_elemental")):
                d = detail(view, ranged)
                controls.append({k: d[k] for k in ("realm", "wave", "role", "loss", "wholly_bounded_handoff_OK",
                                                    "first_handoff_launch", "launch_before_loss_ms")})
            summary.append({k: result[k] for k in ("realm", "run", "protector_batch", "guard_ids", "start_ms",
                                                   "living_at_spawn", "first_non_tank_melee", "losses", "guards")})
    assert len(summary) == 9
    by_key = {(r["realm"], r["protector_batch"]): r for r in summary}
    assert by_key[3, 7]["first_non_tank_melee"]["ms"] == 1723083
    assert [r["ms"] for r in by_key[3, 7]["losses"]] == [1723084]
    assert by_key[5, 8]["losses"][0]["ms"] == 1850970
    assert by_key[1, 10]["losses"][0]["ms"] == 1980484
    by_case = {r["realm"]: r for r in cases}
    assert not by_case[3]["observed_damage_to_new_guards_before_first_melee"]
    assert by_case[1]["wholly_bounded_handoff_OK"] == 13 and not by_case[1]["first_handoff_launch"]
    assert by_case[5]["wholly_bounded_handoff_OK"] == 14 and by_case[5]["launch_before_loss_ms"] == 441
    read(Path(__file__))
    save("summary.json", summary)
    save("case-details.json", cases)
    save("control-comparison.json", controls)
    save("selfcheck.json", dict(nine_windows=True, guardians=27, correct_first_losses=True,
                                no_observed_prior_mage_damage=True, handoff_stall_counts_match=True,
                                actor_identity_and_same_ms_order_preserved=True))
    save("inputs.json", INPUTS)
    print(json.dumps([dict(realm=r["realm"], wave=r["protector_batch"], alive=len(r["living_at_spawn"]),
                           loss_ms=[x["ms"] for x in r["losses"]]) for r in summary]))


if __name__ == "__main__":
    assert span(3, [(1, 10), (4, 20)]) == [10, 20]
    assert span(0, [(1, 10), (4, 20)]) is None and span(5, [(1, 10), (4, 20)]) is None
    main()
