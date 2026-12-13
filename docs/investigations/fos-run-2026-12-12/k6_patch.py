p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old1 = """        // He keeps turning to the picked player: nothing to gain by moving until the sweep starts.
        if (picked == bot)
            return false;
"""
new1 = """        // He keeps turning to the picked player, so no side is safe yet; but the band is as wide at 3 yd as at 20 and
        // leaving it backwards takes his distance plus 2 yd, so walk in during the 3 s cast. Straight in keeps the
        // angle the others take "behind" from. Standing still left him 7-22 yd out: 3-5 ticks, four deaths in
        // fos_final b1 and fos_k5 (17k-hp players die to 3 heroic ticks).
        if (picked == bot)
        {
            float const in = bot->GetExactDist2d(boss);
            if (in <= 4.0f)
                return false;
            float const a = boss->GetAngle(bot);
            return MoveTo(bot->GetMapId(), boss->GetPositionX() + 3.0f * std::cos(a),
                          boss->GetPositionY() + 3.0f * std::sin(a), boss->GetPositionZ(), false, false, false, true,
                          MovementPriority::MOVEMENT_FORCED);
        }
"""
old2 = """        if (inFront && !casting && std::fabs(side) < 1.5f * M_PI / 180.0f)
            return true;
"""
new2 = """        // Only worth it when the side is the short way out; backwards out of the band works whichever way it turns.
        if (inFront && !casting && std::fabs(side) < 1.5f * M_PI / 180.0f &&
            dist * std::cos(side) > boss->GetObjectSize() + bot->GetObjectSize() + 1.0f)
            return true;
"""
for o, n in ((old1, new1), (old2, new2)):
    assert s.count(o) == 1, o[:50]
    s = s.replace(o, n)
open(p, "w").write(s); print("ok")
