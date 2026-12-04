"""Compare the closed checkpoint with successful original-entry archives; offline only."""

import bisect
import collections
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import runpy
import struct

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
BASE = HERE.parent
INPUTS = {}
SPAWNS = {126715, 126716, 126694, 126711, 126712, 126688, 126689, 126706}


def read(path):
    data = path.read_bytes()
    INPUTS[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


def save(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


parser = BASE / "hos-original-full-2026-11-13/analyze.py"
read(parser)
helpers = runpy.run_path(str(parser))
event = helpers["event"]
route = read(ROOT / "azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/599-halls-of-stone.route").decode()
packs = {}
for line in route.splitlines():
    if line.startswith("pack "):
        for spawn in re.search(r"spawns=([\d,]+)", line)[1].split(","):
            packs[int(spawn)] = dict(along=int(line.split()[1]), definition=line)
assert {packs[s]["along"] for s in SPAWNS} == {200, 202, 204}
comparisons, all_rows = [], {}
folders = [(BASE / "tribunal-pickup-action-2026-11-13/brann-checkpoint", 1)] + [
    (BASE / f"hos-original-full-2026-11-13/realm{realm}", realm) for realm in (1, 3, 5)
]
for folder, realm in folders:
    metadata = json.loads(read(folder / "analysis.json"))
    run = metadata["run"]
    party = {int(g): role for g, role in metadata["party"].items()}
    rows = [
        event(line, i)
        for i, line in enumerate(gzip.decompress(read(folder / "events.tsv.gz")).decode().splitlines(), 1)
    ]
    all_rows[realm, run] = rows
    offsets = collections.Counter(
        int(m[1]) - r["ms"] for r in rows if (m := re.search(r"gaze_(?:tick|spawn):ms=(\d+)", r["detail"]))
    )
    offset = offsets.most_common(1)[0][0]
    assert max(abs(x - offset) for x in offsets) <= 3
    lines = gzip.decompress(read(folder / "Playerbots.txt.gz")).decode(errors="replace").splitlines()
    anchors = [(i, int(m[1]) - offset) for i, line in enumerate(lines, 1) if (m := re.search(r"app_ms=(\d+)", line))]
    anchor_lines = [i for i, _ in anchors]
    exit_line = next((i, line) for i, line in enumerate(lines, 1) if "gossip item=39" in line and "Brann" in line)
    k = bisect.bisect_left(anchor_lines, exit_line[0])
    assert 0 < k < len(anchors)
    exit_span = [anchors[k - 1][1], anchors[k][1]]
    identity = {
        r["source"]: int(m[1])
        for r in rows
        if (m := re.search(r"\bspawn_id=(\d+)", r["detail"])) and int(m[1]) in SPAWNS
    }
    creatures = []
    for spawn in sorted(SPAWNS):
        guids = {g for g, s in identity.items() if s == spawn}
        engages = [r for r in rows if r["source"] in guids and r["detail"].startswith("creature_engage:")]
        incoming = [r for r in rows if r["source"] in guids and r["kind"] == "damage" and r["value"] > 0]
        outgoing = [
            r
            for r in rows
            if r["target"] in guids and r["source"] in party and r["kind"] == "damage" and r["value"] > 0
        ]
        creatures.append(
            dict(
                spawn_id=spawn,
                pack=packs[spawn],
                guids=sorted(guids),
                engagements=engages,
                first_target_role=party.get(engages[0]["target"]) if engages else None,
                positive_damage_span=[incoming[0]["ms"], incoming[-1]["ms"]] if incoming else None,
                last_positive_party_damage=outgoing[-1] if outgoing else None,
                post_exit_positive_damage_rows=[r for r in incoming if r["ms"] > exit_span[1]],
            )
        )
    group_starts = {
        along: min((r["ms"] for c in creatures if c["pack"]["along"] == along for r in c["engagements"]), default=None)
        for along in (200, 202, 204)
    }
    comparisons.append(
        dict(
            realm=realm,
            run=run,
            archived_result=metadata["result"],
            party=party,
            exit=dict(line=exit_line[0], raw=exit_line[1], rel_ms_bracket=exit_span),
            group_first_engage_ms=group_starts,
            group200_to202_ms=group_starts[202] - group_starts[200],
            route_join_rows=[
                dict(line=i, raw=line) for i, line in enumerate(lines, 1) if "joins the route at " in line
            ],
            creatures=creatures,
        )
    )
    if run == 2510:
        checkpoint_lines, checkpoint_anchors, checkpoint_offset = lines, anchors, offset

current = comparisons[0]
assert any("joins the route at 1451 yd" in r["raw"] for r in current["route_join_rows"])
assert current["group_first_engage_ms"] == {200: 758732, 202: 769196, 204: 779049}
assert current["group200_to202_ms"] == 10464
assert [r["group200_to202_ms"] for r in comparisons[1:]] == [56006, 77986, 79426]
assert all(not c["post_exit_positive_damage_rows"] for r in comparisons[1:] for c in r["creatures"])
assert all(
    c["engagements"] and c["engagements"][0]["ms"] < r["exit"]["rel_ms_bracket"][0]
    for r in comparisons[1:]
    for c in r["creatures"]
)
save("spawn-comparison.json", comparisons)
rows = all_rows[1, 2510]
priest, tank = 1147, 1146
death = next(r for r in rows if r["kind"] == "death" and r["source"] == priest)
hits = [
    r
    for r in rows
    if 780000 <= r["ms"] <= death["ms"] and r["kind"] == "damage" and r["target"] == priest and r["value"] > 0
]
assert [(r["spell"], r["value"]) for r in hits] == [(42724, 7172), (59152, 7252), (59152, 6569)]
assert death["ms"] == 782219 and sum(r["value"] for r in hits) == 20993
assert not any(
    r["detail"].startswith("heal:")
    and r["target"] == priest
    and r["value"] > 0
    and hits[0]["ms"] <= r["ms"] <= death["ms"]
    for r in rows
)
poses = collections.defaultdict(dict)
history = collections.defaultdict(dict)
for row in rows:
    if not 770000 <= row["ms"] <= death["ms"]:
        continue
    if row["detail"].startswith("pos:") and row["source"] in (tank, priest):
        poses[row["ms"]][row["source"]] = list(map(float, row["detail"][4:].split(",")))
    elif row["detail"].startswith("heal_actions:"):
        _, index, text = row["detail"].split(":", 2)
        history[row["ms"]][int(index)] = text
geometry = [
    dict(ms=ms, tank=p[tank], priest=p[priest], distance3d=math.dist(p[tank], p[priest]))
    for ms, p in sorted(poses.items())
    if tank in p and priest in p
]
taunt = gzip.decompress(read(folders[0][0] / "TribunalTaunt.txt.gz")).decode().splitlines()
movement = [
    dict(line=i, ms=int(m[1]) - checkpoint_offset, raw=line)
    for i, line in enumerate(taunt, 1)
    if (m := re.search(r"app_ms=(\d+)", line))
    and 770000 <= int(m[1]) - checkpoint_offset <= death["ms"]
    and ("Low: 1147" in line or "Jeisdebnfive" in line)
]
assert any(r["ms"] == 775314 and "los=false" in r["raw"] for r in movement)
assert any(
    r["ms"] == 778532
    and "action='flee'" in r["raw"]
    and "accepted_direct" in r["raw"]
    and "destination=1029.133,661.010,202.565" in r["raw"]
    for r in movement
)
failures = []
anchor_lines = [i for i, _ in checkpoint_anchors]
for i, line in enumerate(checkpoint_lines, 1):
    k = bisect.bisect_left(anchor_lines, i)
    if not (0 < k < len(checkpoint_anchors)):
        continue
    lower, upper = checkpoint_anchors[k - 1][1], checkpoint_anchors[k][1]
    if (
        780000 <= lower <= upper <= death["ms"]
        and "bot name: Jeisdebnfive" in line
        and "CanCastSpell Check Failed." in line
    ):
        failures.append(dict(line=i, rel_ms_bracket=[lower, upper], raw=line))
save(
    "first-death.json",
    dict(
        death=death,
        hits=hits,
        damage=20993,
        burst_ms=1258,
        geometry=geometry,
        movement=movement,
        cast_failure_rows=failures,
        history=[dict(ms=ms, raw="".join(parts[i] for i in sorted(parts))) for ms, parts in sorted(history.items())],
        native_window=[r for r in rows if 775000 <= r["ms"] <= death["ms"]],
    ),
)

data = read(ROOT / "data/world/dbc/Spell.dbc")
magic, count, columns, size, _ = struct.unpack_from("<4s4I", data)
assert magic == b"WDBC" and size == 4 * columns
strings = data[20 + count * size :]
spells = {}
for r in struct.iter_unpack(f"<{columns}I", data[20 : 20 + count * size]):
    if r[0] in (59152, 35010, 42724):
        spells[r[0]] = dict(
            name=next(strings[o:].split(b"\0", 1)[0].decode() for o in r[136:152] if o),
            cast_index=r[28],
            targetA=list(r[86:89]),
            radius_indices=list(r[92:95]),
            chain_targets=list(r[104:107]),
        )
assert spells[59152] == dict(
    name="Forked Lightning", cast_index=5, targetA=[24, 0, 0], radius_indices=[10, 0, 0], chain_targets=[0, 0, 0]
)
radius = read(ROOT / "data/world/dbc/SpellRadius.dbc")
_, n, _, s, _ = struct.unpack_from("<4s4I", radius)
radius30 = next(r[1] for r in struct.iter_unpack("<I3f", radius[20 : 20 + n * s]) if r[0] == 10)
assert radius30 == 30
cast_data = read(ROOT / "data/world/dbc/SpellCastTimes.dbc")
_, n, _, s, _ = struct.unpack_from("<4s4I", cast_data)
cast_ms = next(r[1] for r in struct.iter_unpack("<4I", cast_data[20 : 20 + n * s]) if r[0] == 5)
assert cast_ms == 2000
save(
    "spell-data.json",
    dict(
        spells=spells,
        forked_dbc_radius=radius30,
        forked_dbc_cast_ms=cast_ms,
        limit="Runtime spell_cone overrides and caster facing are not sampled; no exact cone reconstruction.",
    ),
)
snippets = {}
for relative, markers in {
    "modules/mod-playerbots/src/Ai/Base/Actions/DungeonRunActions.cpp": [
        "float DungeonRunAdvanceAction::StartAlong",
        "item.along < _startAlong",
    ],
    "modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp": [
        "bool TribunalHealerFleeAction::Execute",
        "bool TribunalHealerReachToHealAction::Execute",
    ],
    "modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSTriggers.cpp": ["bool HoSTribunal::IsHealerActive"],
    "modules/mod-playerbots/src/Ai/Base/Actions/MovementActions.cpp": [
        "bool MovementAction::ReachCombatTo",
        "bool FleeAction::Execute",
    ],
    "modules/mod-playerbots/src/Ai/Base/Actions/ReachTargetActions.cpp": ["bool ReachPartyMemberToHealAction::Execute"],
    "src/server/game/Spells/SpellInfo.cpp": ["// 24 TARGET_UNIT_CONE_ENEMY_24"],
    "src/server/game/Spells/Spell.cpp": ["void Spell::SelectImplicitConeTargets"],
    "src/server/shared/DataStores/DBCStructure.h": ["86-88", "92-94", "104-106"],
    "src/server/shared/SharedDefines.h": ["TARGET_UNIT_CONE_ENEMY_24          = 24"],
}.items():
    path = ROOT / "azerothcore-wotlk" / relative
    lines = read(path).decode().splitlines()
    snippets[relative] = [
        dict(line=i, raw=line) for i, line in enumerate(lines, 1) if any(marker in line for marker in markers)
    ]
    assert snippets[relative]
save("source-review.json", snippets)
save(
    "summary.json",
    dict(
        run=2510,
        reviewed_successes=[dict(realm=r["realm"], run=r["run"]) for r in comparisons[1:]],
        checkpoint_route_join="1451 yd",
        affected_route_packs=[200, 202, 204],
        checkpoint_group200_to202_ms=10464,
        success_group200_to202_ms=[56006, 77986, 79426],
        successful_original_entry_post_exit_damage_rows=0,
        first_death_damage=20993,
        forked_lightning_is_cone=True,
        product_changes=0,
        builds=0,
        new_runs=0,
        limits=[
            "First engagement victim is not proof of the first threat source.",
            "NPC deaths are filtered; last positive damage is not a kill confirmation.",
            "Checkpoint is a valid combat failure, not an original-entry denominator member.",
            "No orientation or continuous threat/aura table supports exact safe-position selection.",
        ],
    ),
)
read(Path(__file__))
save("inputs.json", INPUTS)
print("PASS: spawn mapping, four closed archives, first-death/movement and local DBC assertions")
