"""Check the captured before/after trade smoke; does not start or change a server."""
import json
from pathlib import Path

base = Path(__file__).parent
before = json.loads((base / "r2b-result.json").read_text())
after = json.loads((base / "r3-result.json").read_text())
assert before["deferred_count"] >= 3 and not before["spell_rows"], before
assert "spell=58790 item=37169 own=true" in (base / "r2b-enchant-trace.txt").read_text()
assert after["in_trade_own_count"] >= 1, after
assert any(row.split("\t")[2] == "58790" for row in after["spell_rows"].splitlines()), after
assert "spell=58790 item=37169 own=true" in (base / "r3-enchant-trace.txt").read_text()
print("PASS: own weapon deferred without casting before; cast during trade after")
