"""Replay run2503's first death from archived inputs; no server/DB access."""
import bisect
import gzip
import hashlib
import json
from pathlib import Path
import re
import struct

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = next(p for p in HERE.parents if (p / "docs/START-HERE.md").exists())
inputs = {}


def read(path):
    data = path.read_bytes()
    inputs[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data


lines = gzip.decompress(read(BASE / "n1-realm1-events.tsv.gz")).decode().splitlines()
events = []
for line_number, line in enumerate(lines, 1):
    cells = line.split("\t")
    assert len(cells) == 8
    ms, kind, source, target, spell, entry, value, detail = cells
    events.append(dict(line=line_number, ms=int(ms), kind=kind, source=int(source),
                       target=int(target), spell=int(spell), entry=int(entry),
                       value=int(value), detail=detail))

fatal = [e for e in events if e["kind"] == "damage" and e["source"] in (217, 218)
         and e["target"] == 1149 and 505900 <= e["ms"] <= 506200]
assert [(e["ms"], e["source"], e["spell"], e["value"]) for e in fatal] == [
    (505929, 217, 42724, 7550), (506194, 218, 42724, 7679)]
death_ms = fatal[-1]["ms"]
rd_hits = [e for e in events if e["ms"] == 498680 and e["source"] == 1146
           and e["kind"] == "spell" and e["spell"] == 31790]
assert {e["target"] for e in rd_hits} == {216, 217, 218}
assert all("miss=0" in e["detail"] for e in rd_hits)
last_taunts = {spell: max((e for e in events if e["source"] == 1146
                             and e["kind"] == "spell" and e["spell"] == spell
                             and e["ms"] < death_ms), key=lambda e: e["ms"])
               for spell in (31789, 62124)}
assert {k: e["ms"] for k, e in last_taunts.items()} == {31789: 498680, 62124: 499963}

trace = read(BASE / "n1-realm1-TribunalTaunt.txt").decode().splitlines()
cd_samples = []
for number, line in enumerate(trace, 1):
    if not line.startswith("tribunal-taunt-cast "):
        continue
    fields = dict(re.findall(r"(\w+)=([^ ]+)", line))
    if fields["tank"] != "1146" or fields["spell"] != "31789":
        continue
    ms = int(fields["app_ms"]) - 12099
    if not 504000 <= ms <= 506500:
        continue
    # Trace samples, rather than DBC alone, establish live cooldown expiry.
    ready = {31789: ms + int(fields["cd_ms"]), 62124: ms + int(fields["hor_cd_ms"])}
    assert ready == {31789: 506680, 62124: 507963}
    cd_samples.append(dict(line=number, ms=ms, ready_ms=ready, raw=line))
assert len(cd_samples) == 4

tank_damage = {guard: [e for e in events if e["source"] == 1146 and e["target"] == guard
                      and e["kind"] == "damage" and e["value"] > 0 and 498680 <= e["ms"]]
               for guard in (217, 218)}
assert not any(e["ms"] <= death_ms for damage in tank_damage.values() for e in damage)
assert tank_damage[217][0]["ms"] == 506468
consecrations = [e for e in events if e["source"] == 1146 and e["kind"] == "spell"
                and e["spell"] == 48819]
previous = max((e for e in consecrations if e["ms"] < death_ms), key=lambda e: e["ms"])
following = min((e for e in consecrations if e["ms"] > death_ms), key=lambda e: e["ms"])
assert (previous["ms"], following["ms"]) == (478673, 507661)
heal, = [e for e in events if e["ms"] == 505930 and e["source"] == 1147
         and e["target"] == 1149 and e["detail"].startswith("heal:")]
assert heal["value"] == 2887 and "receiver_hp=7355 receiver_max_hp=15593" in heal["detail"]
assert any(e["ms"] == 505248 and e["source"] == 1149
           and e["detail"].startswith("resource:hp=12018/15593 ") for e in events)
assert 12018 - fatal[0]["value"] == 4468
assert 4468 + heal["value"] == 7355
assert 4468 / 15593 > 0.25 and 7355 / 15593 > 0.45

raw = gzip.decompress(read(BASE / "n1-realm1-playerbots.txt.gz")).decode().splitlines()
anchors = [(i, int(m.group(1)) - 12099) for i, line in enumerate(raw)
           if (m := re.search(r"app_ms=(\d+)", line))]
anchor_lines = [a[0] for a in anchors]
ticks = []
for i, line in enumerate(raw):
    if line != "Jeisdeanfive A:consecration - USELESS":
        continue
    k = bisect.bisect_left(anchor_lines, i)
    if not (k and k < len(anchors) and 500000 <= anchors[k - 1][1] <= 507000):
        continue
    # Retain a bounded context with original raw line numbers. These are time brackets,
    # not exact action clocks; other bots' lines remain available in the archived input.
    context = [(j + 1, raw[j]) for j in range(max(0, i - 45), min(len(raw), i + 30))
               if "Jeisdeanfive" in raw[j]]
    ticks.append(dict(line=i + 1, rel_ms_bracket=[anchors[k - 1][1], anchors[k][1]],
                      priority_52=any("PUSH:consecration - 52." in text for _, text in context),
                      context=context))
assert len(ticks) == 4 and sum(t["priority_52"] for t in ticks) == 2

def dbc(name, ids, fmt=None):
    data = read(ROOT / "data/world/dbc" / name)
    magic, count, columns, size, _ = struct.unpack_from("<4s4I", data)
    assert magic == b"WDBC"
    return {r[0]: r for r in struct.iter_unpack(fmt or f"<{columns}I", data[20:20 + count * size])
            if r[0] in ids}

spell_data = dbc("Spell.dbc", {48819, 45438, 42917, 1953, 55342, 66})
radius, = dbc("SpellRadius.dbc", {spell_data[48819][92]}, "<I3f").values()
assert radius[1] == 8.0 and spell_data[48819][30] == 8000
defense = {}
for spell in (45438, 42917, 1953, 55342, 66):
    casts = [e for e in events if e["source"] == 1149 and e["kind"] == "spell"
             and e["spell"] == spell and e["ms"] < death_ms]
    defense[spell] = dict(last_event=max(casts, key=lambda e: e["ms"]) if casts else None,
                          dbc_recovery_ms=spell_data[spell][29], dbc_category_ms=spell_data[spell][30])
assert defense[45438]["last_event"]["ms"] == 405876

source_paths = [
    "Ai/Class/Paladin/Actions/PaladinActions.h",
    "Ai/Base/Actions/GenericSpellActions.cpp",
    "Ai/Base/Value/SpellCastUsefulValue.cpp",
    "Ai/Base/Trigger/RangeTriggers.cpp",
    "Ai/Class/Paladin/Strategy/TankPaladinStrategy.cpp",
    "Ai/Class/Mage/Strategy/GenericMageStrategy.cpp",
    "Ai/Class/Mage/MageTriggers.h",
]
sources = []
for name in source_paths:
    path = ROOT / "azerothcore-wotlk/modules/mod-playerbots/src" / name
    source = read(path).decode().splitlines()
    if name.endswith("PaladinActions.h"):
        assert 'MELEE_ACTION(CastConsecrationAction, "consecration");' in source
    if name.endswith("GenericSpellActions.cpp"):
        start = next(i for i, line in enumerate(source) if line == "bool CastMeleeSpellAction::isUseful()")
        assert "IsWithinMeleeRange(target)" in "\n".join(source[start:start + 10])
    sources.append(dict(path=str(path.relative_to(ROOT)), sha256=inputs[str(path.relative_to(ROOT))]))
config = read(ROOT / "azerothcore-wotlk/env/dist/etc/modules/playerbots.conf").decode()
assert "Playerbots.CriticalHealth = 25" in config and "Playerbots.LowHealth = 45" in config

report = dict(
    run="realm1/run2503", app_minus_rel_ms=12099, clock_tolerance_ms=1,
    fatal=fatal, fatal_total=sum(e["value"] for e in fatal), interval_ms=fatal[1]["ms"] - fatal[0]["ms"],
    rd_hits=rd_hits, last_taunts=last_taunts, cooldown_samples=cd_samples,
    cooldown_remaining_at_death_ms={31789: 506680 - death_ms, 62124: 507963 - death_ms},
    first_tank_damage_after_rd={k: v[0] for k, v in tank_damage.items()},
    previous_consecration=previous, next_consecration=following, consecration_radius_yd=radius[1],
    action_ticks=ticks, heal=heal, hp_after_first_hit=4468, hp_after_heal=7355,
    mage_defenses=defense, sources=sources,
    limits=["USELESS branch itself was not traced; current-target melee gate is a source-backed hypothesis.",
            "Unclocked action rows have adjacent-anchor brackets only; state snapshots are not decision frames.",
            "DBC cooldowns omit talent/glyph/server modifiers; taunt expiry uses live traces.",
            "Damage establishes absent damage threat, not complete threat-table contents or counterfactual survival."],
    input_sha256=inputs)
(HERE / "analysis.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
window = [lines[e["line"] - 1] for e in events if 498500 <= e["ms"] <= 509000
          and ((e["source"] == 1146 and (e["kind"] in ("spell", "damage") or e["detail"].startswith("tank_")))
               or (e["source"] == 1149 and (e["kind"] in ("spell", "damage", "death")
                                            or e["detail"].startswith("resource:")))
               or (e["target"] == 1149 and e["kind"] in ("spell", "damage", "death"))
               or (e["target"] == 1149 and e["detail"].startswith("heal:")))]
(HERE / "native-window.tsv").write_text("\n".join(window) + "\n")
trace_window = [f"{n}\t{line}" for n, line in enumerate(trace, 1)
                if (m := re.search(r"app_ms=(\d+)", line)) and 515000 <= int(m.group(1)) <= 519800
                and ("tank=1146" in line or "bot=Jeisdeanfive " in line)]
(HERE / "tank-trace-window.tsv").write_text("\n".join(trace_window) + "\n")
print(f"PASS: {len(fatal)} fatal hits / {report['fatal_total']} damage / {report['interval_ms']}ms; "
      f"4 USELESS ticks, 2 at priority52; live taunt CDs verified; no game changes.")
