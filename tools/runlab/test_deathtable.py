#!/usr/bin/env python3
"""Self-check of deathtable.py --check: TODO rows and evidence-less "unavoidable" fail, filled rows pass."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import deathtable  # noqa: E402

HEAD = "| # | a | b | 第一偏离 | 处理 |\n|---|---|---|---|---|\n"
cases = {
    "| 1 | x | y | TODO | TODO |": 1,
    "| 1 | x | y | 坦克锁定楼梯唤雷者 | 第 28 项 |": 0,
    "| 1 | x | y | 全队昏迷 | 躲不掉 |": 1,
    "| 1 | x | y | 全队昏迷 | 躲不掉，证据: Spell.dbc 59726 半径 100 码 |": 0,
}
for row, want in cases.items():
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(HEAD + row + "\n")
    got = deathtable.check(f.name)
    assert got == want, (row, got)
print("ok")
