p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old = """            if (PlayerbotAI::IsRanged(bot))
            {
                return Move(bot->GetAngle(boss), fmin(bot->GetExactDist2d(boss) - 6.5f, maxMovement));
            }
            else
            {
                return Move(bot->GetAngle(boss), fmin(bot->GetExactDist2d(boss) - 2.0f, maxMovement));
            }"""
new = """            // FORCED, like the hazard escapes elsewhere: at the default priority MoveTo refuses a new point until the
            // last move's time has run out, even when a cast stopped that move.
            float const step = fmin(bot->GetExactDist2d(boss) - (PlayerbotAI::IsRanged(bot) ? 6.5f : 2.0f), maxMovement);
            float const angle = bot->GetAngle(boss);
            float const x = bot->GetPositionX() + std::cos(angle) * step;
            float const y = bot->GetPositionY() + std::sin(angle) * step;
            return MoveTo(bot->GetMapId(), x, y, boss->GetPositionZ(), false, false, false, true,
                          MovementPriority::MOVEMENT_FORCED);"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new)); print("ok")
