"""Summarize the frozen facing candidate's single Brann checkpoint."""
import gzip
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE / "brann-checkpoint"
events = []
with gzip.open(RUN / "n1-realm1-events.tsv.gz", "rt") as file:
    for line in file:
        ms, kind, src, dst, spell, entry, amount, detail = line.rstrip("\n").split("\t", 7)
        events.append(dict(ms=int(ms), kind=kind, src=int(src), dst=int(dst), spell=int(spell),
                           entry=int(entry), amount=int(amount), detail=detail))
offsets = Counter(int(match[1]) - row["ms"] for row in events
                  if (match := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", row["detail"])))
offset = offsets.most_common(1)[0][0]
assert set(offsets) == {12074, 12075}
names = {"Jeisdednfive": 1149, "Jeisdeenfive": 1150}
records = []
for line in (RUN / "n1-realm1-protector-handoff.txt").read_text().splitlines():
    row = dict(re.findall(r"(\w+)=([^ ]+)", line))
    row["app_ms"] = int(row["app_ms"])
    row["ms"] = row["app_ms"] - offset
    row["guard"] = int(row["protector"])
    row["kind"] = row.get("state", "move" if "end" in row else "cancel")
    records.append(row)
states = Counter(row["kind"] for row in records)
confirmations = [row for row in records if row["kind"] == "confirmed"]
assert all(row["victim"] == row["tank"] == "1146" for row in confirmations)
candidate_rows = []
for line in (RUN / "n1-realm1-TribunalTaunt.txt").read_text().splitlines():
    if "tribunal-taunt-candidate " in line:
        candidate_rows.append(dict(re.findall(r"(\w+)=([^ ]+)", line)))
for row in confirmations:
    row["nearby_external_tank_sample"] = any(
        int(sample["guard"]) == row["guard"] and sample["victim"] == "1146" and
        abs(int(sample["app_ms"]) - row["app_ms"]) <= 1000 for sample in candidate_rows)

pending = defaultdict(set)
groups = defaultdict(list)
active = {}
for row in records:
    bot = row["bot"]
    if row["kind"] == "tracking":
        if not pending[bot]:
            active[bot] = dict(start_ms=row["ms"], guards=[], confirmations=[], released=[])
        pending[bot].add(row["guard"])
        active[bot]["guards"].append(row["guard"])
    elif row["kind"] in ("confirmed", "released"):
        assert row["guard"] in pending[bot], row
        pending[bot].remove(row["guard"])
        active[bot]["confirmations" if row["kind"] == "confirmed" else "released"].append(row["guard"])
        if not pending[bot]:
            group = active.pop(bot)
            group.update(end_ms=row["ms"], duration_ms=row["ms"] - group["start_ms"])
            groups[bot].append(group)
for bot, group in active.items():
    group["unconfirmed_guards"] = sorted(pending[bot])
    groups[bot].append(group)

waits = []
for bot in names:
    block = None
    for row in (row for row in records if row["bot"] == bot):
        if row["kind"] in ("tracking", "released", "cancel"):
            continue
        if row["kind"] == "no_safe_path":
            if block is None:
                block = dict(bot=bot, start_ms=row["ms"], samples=0)
            block.update(last_ms=row["ms"], samples=block["samples"] + 1)
        elif block is not None:
            block.update(next_ms=row["ms"], next_kind=row["kind"],
                         duration_to_next_ms=row["ms"] - block["start_ms"])
            waits.append(block)
            block = None
    if block:
        waits.append(block)

positions = {}
alive = {}
for row in events:
    if row["detail"].startswith("pos:"):
        positions[row["ms"], row["src"]] = tuple(map(float, row["detail"][4:].split(",")))
    if row["detail"].startswith("resource:"):
        alive[row["ms"], row["src"]] = "alive=true" in row["detail"]
moves = []
for row in (row for row in records if row["kind"] == "move"):
    end = tuple(map(float, row["end"].strip("()").split(",")))
    samples = [(ms, math.dist(pos, end)) for (ms, src), pos in positions.items()
               if src == names[row["bot"]] and row["ms"] <= ms <= row["ms"] + 3500
               and alive.get((ms, src), False)]
    moves.append(dict(ms=row["ms"], bot=row["bot"], guard=row["guard"], endpoint=end,
                      sampled_alive_arrival=any(distance <= 1 for _, distance in samples)))

manual_spells = {1149: {42833, 42940, 55360, 42873, 42926, 42859, 42891},
                 1150: {49238, 49271, 60043, 49233, 49231}}
resumptions = []
for bot, windows in groups.items():
    for i, window in enumerate(windows):
        if not window["confirmations"] or "end_ms" not in window:
            continue
        next_start = windows[i + 1]["start_ms"] if i + 1 < len(windows) else 513058
        spell = next((row for row in events if row["kind"] == "spell" and row["src"] == names[bot] and
                      window["end_ms"] <= row["ms"] < next_start and row["spell"] in manual_spells[names[bot]]), None)
        resumptions.append(dict(bot=bot, confirmed_ms=window["end_ms"], spell=spell,
                                delay_ms=spell["ms"] - window["end_ms"] if spell else None))

deaths = [row for row in events if row["kind"] == "death"]
assert deaths[0]["src"] == 1147 and deaths[0]["ms"] == 488435
gaze_damage = [row for row in events if row["kind"] == "damage" and row["dst"] == 1147 and
               row["src"] == 216]
cleave = json.loads((RUN / "cleave-analysis.json").read_text())
cleave_damage = defaultdict(lambda: dict(count=0, amount=0))
for cast in cleave["casts"]:
    for hit in cast["hits"]:
        if hit["amount"] > 0:
            cleave_damage[hit["victim"]]["count"] += 1
            cleave_damage[hit["victim"]]["amount"] += hit["amount"]
assert 1149 not in cleave_damage and 1150 not in cleave_damage
route = (RUN / "n1-realm1-route-debug.tsv").read_text()
result = dict(run=2501, attempt=1788429724, result="wipe", duration_ms=513058,
              clock_offsets_ms=dict(offsets), handoff_states=dict(states),
              confirmations=confirmations, distinct_confirmed_guards=len({row["guard"] for row in confirmations}),
              groups=dict(groups), no_safe_path_waits=waits, moves=moves, resumptions=resumptions,
              cleave_counts=cleave["counts"], cleave_casts=len(cleave["casts"]),
              positive_cleave_damage=dict(cleave_damage), deaths=deaths,
              healer_gaze_216=gaze_damage, exit_gossip_seen="gossip item=39 Brann Bronzebeard" in route)
result["remote_cleave_selections"] = [
    dict(ms=cast["app_ms"] - offset, guard=cast["guard_guid"], primary=cast["primary_guid"],
         target=row["target_guid"], miss=row["miss"])
    for cast in cleave["casts"] for row in cast["records"]
    if row["kind"] == "result" and row["target_guid"] in (1149, 1150)]
assert len(result["remote_cleave_selections"]) == 2
assert all(row["target"] == 1149 and row["miss"] == 7 for row in result["remote_cleave_selections"])
result["mage_ice_block"] = [row for row in events
                           if row["kind"] == "spell" and row["src"] == 1149 and row["spell"] == 45438]
result["other_teammate_while_pending"] = []
for bot, windows in groups.items():
    for window in windows:
        for sample in candidate_rows:
            ms = int(sample["app_ms"]) - offset
            if (int(sample["guard"]) in window["guards"] and
                    window["start_ms"] <= ms <= window.get("end_ms", 513058) and
                    sample["victim"] not in ("1146", str(names[bot]))):
                result["other_teammate_while_pending"].append(
                    dict(bot=bot, ms=ms, guard=int(sample["guard"]), victim=int(sample["victim"])))
result["coverage_limit"] = "The last selection has four local members after healer teleport at rel_ms=511444."
(RUN / "analysis.json").write_text(json.dumps(result, indent=2) + "\n")
print("states", states, "distinct confirmed", result["distinct_confirmed_guards"])
print("external confirmations", sum(row["nearby_external_tank_sample"] for row in confirmations))
print("moves", len(moves), "alive arrivals", sum(row["sampled_alive_arrival"] for row in moves))
print("resumptions", [(row["bot"], row["delay_ms"]) for row in resumptions])
print("no-safe-path", sorted([row.get("duration_to_next_ms", row["last_ms"] - row["start_ms"])
                              for row in waits], reverse=True))
print("healer gaze", len(gaze_damage), sum(row["amount"] for row in gaze_damage))
