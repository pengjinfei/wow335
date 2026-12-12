"""Removes the two temporary Wailing diagnostics (playerbots fos-wail-diag, core fos-wail-beam). Behaviour unchanged."""
import subprocess
pb = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(pb).read()
old = s[s.index("        bool moved = false;\n"):s.index("        // In his front half while the beam sweeps")]
new = """        bool moved = false;
        if (bot->GetExactDist2d(x, y) > 2.5f)
            moved = MoveTo(bot->GetMapId(), x, y, boss->GetPositionZ(), false, false, false, true,
                           MovementPriority::MOVEMENT_FORCED);
"""
assert "fos-wail-diag" in old and s.count(old) == 1
s = s.replace(old, new); assert "fos-wail-diag" not in s
open(pb, "w").write(s)
core = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk"
subprocess.check_call(["git", "-C", core, "checkout", "--", "src/server/scripts/Northrend/FrozenHalls/ForgeOfSouls/boss_devourer_of_souls.cpp"])
subprocess.check_call(["touch", core + "/src/server/scripts/Northrend/FrozenHalls/ForgeOfSouls/boss_devourer_of_souls.cpp"])
print("ok")
