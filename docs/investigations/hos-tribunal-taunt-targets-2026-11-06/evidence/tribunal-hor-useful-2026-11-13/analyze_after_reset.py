"""Extract the archived run2509 first-death window using the existing parsers."""

import gzip
import hashlib
import json
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
OUT = HERE / "brann-after-reset"
PARSER = HERE.parent / "tribunal-handoff-review-2026-11-13/replay.py"
helpers = runpy.run_path(str(PARSER))
rows = [helpers["EVENT"](line, i) for i, line in enumerate(
    gzip.decompress((OUT / "events.tsv.gz").read_bytes()).decode().splitlines(), 1)]
chains = json.loads(gzip.decompress((OUT / "guard-chains.json.gz").read_bytes()))[0]
offset = chains["app_minus_rel_ms"]
party = {int(g): spec for g, spec in chains["party"].items()}
mage = next(g for g, spec in party.items() if spec == "mage_fire")
tank = next(g for g, spec in party.items() if spec == "paladin_prot")
death = next(r for r in rows if r["kind"] == "death" and r["source"] == mage)
guards = [g for g in chains["guards"] if death["ms"]-3000 <= g["spawn"]["ms"] <= death["ms"]]
guard_ids = {g["guard"] for g in guards}
hits = [r for r in rows if death["ms"]-1 <= r["ms"] <= death["ms"] and
        r["kind"] == "damage" and r["source"] in guard_ids and r["target"] == mage]
assert death["ms"] == 409938 and guard_ids == {213, 214, 215}
assert len(hits) == 3 and all(r["spell"] == 0 for r in hits)
assert sum(r["value"] for r in hits) == 14740
taunts = [r for r in rows if guards[0]["spawn"]["ms"] <= r["ms"] <= death["ms"] and
          r["kind"] == "spell" and r["source"] == tank and r["spell"] in (62124, 31789, 31790)]
assert not taunts
trace = []
for i, line in enumerate(gzip.decompress((OUT / "TribunalTaunt.txt.gz").read_bytes()).decode().splitlines(), 1):
    clock = re.search(r"app_ms=(\d+)", line)
    if clock and 406500 <= int(clock[1])-offset <= 410500:
        trace.append(dict(line=i, ms=int(clock[1])-offset, tag=line.split()[0],
                          fields=helpers["FIELDS"](line), raw=line))
window = [r for r in rows if 406500 <= r["ms"] <= 410500 and
          (r["source"] in guard_ids | set(party) or r["target"] in guard_ids | set(party))]
pulls = [dict(line=i, raw=line) for i, line in enumerate(
    gzip.decompress((OUT / "Playerbots.txt.gz").read_bytes()).decode().splitlines(), 1)
    if line.endswith(" A:pull action - OK")]
pmon = json.loads((OUT / "pmon.json").read_text())
metric = [dict(type=m["type"], **r) for m in pmon["metrics"] for r in m.get("rows", [])
          if r["name"] == "hand of reckoning"]
report = dict(
    run=2509, realm=1, first_death=death, guards=sorted(guard_ids),
    lethal_hits=hits, lethal_damage=sum(r["value"] for r in hits),
    last_living_resource=next(r for r in reversed(rows) if r["ms"] < death["ms"] and
                             r["source"] == mage and r["detail"].startswith("resource:")),
    taunts_between_wave_spawn_and_first_death=taunts,
    guard_first_contacts=[{k: g[k] for k in ("guard", "wave", "spawn", "first_candidate", "first_tank_damage")}
                          for g in guards],
    native_window=window, trace_window=trace, general_pull_ok_rows=pulls,
    hand_of_reckoning_pmon=metric,
    limits=["Same-frame spell=0 damage is melee, not Cleave 42724.",
            "Frost Nova damage precedes the melee burst; aura application and a continuous threat table are absent.",
            "RD strict_result=255 is SPELL_CAST_OK, not an actual cast or proof which three of five attackers it would pick.",
            "A last victim snapshot is not necessarily the victim at the lethal swing.",
            "Unclocked successful general pull rows do not identify the pull spell.",
            "Action pmon rows do not isolate isUseful or establish performance equivalence."])
(OUT / "first-death-audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
inputs = [PARSER, Path(__file__), OUT / "events.tsv.gz", OUT / "guard-chains.json.gz",
          OUT / "TribunalTaunt.txt.gz", OUT / "Playerbots.txt.gz", OUT / "pmon.json"]
(OUT / "first-death-inputs.json").write_text(json.dumps(
    {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}, indent=2) + "\n")
print(json.dumps(dict(run=2509, first_death_ms=death["ms"], lethal_melee_damage=report["lethal_damage"],
                      general_pull_ok=len(pulls), hor_pmon=metric), ensure_ascii=False))
