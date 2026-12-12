p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old = """        if (ReaperNovaReaches(bot, x, y, 2.5f) || !bot->IsWithinLOS(x, y, bot->GetPositionZ()))
            continue;
        if (tank && tank != bot &&
            (tank->GetExactDist2d(x, y) > 28.0f ||
             !tank->IsWithinLOS(x, y, bot->GetPositionZ() + bot->GetCollisionHeight())))
            continue;
        return MoveTo(bot->GetMapId(), x, y, bot->GetPositionZ(), false, false, false, false,
                      MovementPriority::MOVEMENT_FORCED);"""
new = """        // The ground there, not the bot's height: on pack 732's ramp a spot 6 yd lower passed the sight checks at
        // his own height, and the healer down there never saw the tank again; he died on her 60% mana (fos_w realm4).
        float const z = bot->GetMapHeight(x, y, bot->GetPositionZ() + 2.0f);
        if (z == INVALID_HEIGHT || std::fabs(z - bot->GetPositionZ()) > 3.0f)
            continue;
        if (ReaperNovaReaches(bot, x, y, 2.5f) || !bot->IsWithinLOS(x, y, z))
            continue;
        if (tank && tank != bot &&
            (tank->GetExactDist2d(x, y) > 28.0f || !tank->IsWithinLOS(x, y, z + bot->GetCollisionHeight())))
            continue;
        return MoveTo(bot->GetMapId(), x, y, z, false, false, false, false, MovementPriority::MOVEMENT_FORCED);"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new)); print("ok")
