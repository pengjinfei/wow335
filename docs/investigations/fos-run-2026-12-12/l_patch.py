p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old = """        if (bot->GetExactDist2d(boss) > maxMovement && (hasAura || BronjahmStormPhase(boss)))
        {
            // FORCED, like the hazard escapes elsewhere: at the default priority MoveTo refuses a new point until the
            // last move's time has run out, even when a cast stopped that move.
            float const step = fmin(bot->GetExactDist2d(boss) - (PlayerbotAI::IsRanged(bot) ? 6.5f : 2.0f), maxMovement);"""
new = """        // Stack on him, ranged too: Fear (68950, on someone within 10 yd) runs its target away from him, and from the
        // ranged spot at 6.5 yd that is outside within a second; the slowed walk back under the storm plus Magic's
        // Bane killed a warlock from full health in 2.5 s (2026-12-13 fos_jk realm5). Players stack on top of him.
        constexpr float stackDistance = 4.0f;
        if (bot->GetExactDist2d(boss) > stackDistance && (hasAura || BronjahmStormPhase(boss)))
        {
            // FORCED, like the hazard escapes elsewhere: at the default priority MoveTo refuses a new point until the
            // last move's time has run out, even when a cast stopped that move.
            float const step = fmin(bot->GetExactDist2d(boss) - 2.0f, maxMovement);"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new)); print("ok")
