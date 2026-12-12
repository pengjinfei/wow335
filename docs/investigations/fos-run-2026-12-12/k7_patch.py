p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old1 = """            if (in <= 4.0f)
                return false;
"""
new1 = """            // Hold the tick there: let go, he started a 1.7 s Lightning Bolt as the cast ended and stood in the band
            // through 3-4 ticks with K6 (fos_k6 realm2, realm3).
            if (in <= 4.0f)
                return true;
"""
old2 = """            if (bot->GetExactDist2d(ex, ey) > 1.0f)
                return MoveTo(bot->GetMapId(), ex, ey, boss->GetPositionZ(), false, false, false, true,
                              MovementPriority::MOVEMENT_FORCED);"""
new2 = """            if (bot->GetExactDist2d(ex, ey) > 1.0f)
            {
                // MoveTo does not stop a cast already running, and every tick in the band is 5-8k.
                if (bot->IsNonMeleeSpellCast(false))
                    bot->InterruptNonMeleeSpells(false);
                return MoveTo(bot->GetMapId(), ex, ey, boss->GetPositionZ(), false, false, false, true,
                              MovementPriority::MOVEMENT_FORCED);
            }"""
for o, n in ((old1, new1), (old2, new2)):
    assert s.count(o) == 1, o[:50]
    s = s.replace(o, n)
open(p, "w").write(s); print("ok")
