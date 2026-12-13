p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old = """        float const rel = Position::NormalizeOrientation(boss->GetAngle(bot) - facing);
        float const side = rel > M_PI ? rel - 2 * M_PI : rel;
        bool const inFront = std::fabs(side) < M_PI / 2;"""
new = """        float const rel = Position::NormalizeOrientation(boss->GetAngle(bot) - facing);
        float const side = rel > M_PI ? rel - 2 * M_PI : rel;
        bool const inFront = std::fabs(side) < M_PI / 2;

        // The beam is a band, not a thin cone: spell_custom_attr gives 68873/70324 SPELL_ATTR0_CU_CONE_LINE, so the
        // core hits everyone in his front half whose distance from the beam's line is under his object size plus
        // theirs (Position::HasInLine): about 7.9 yd each side. The picked player 23 yd out was hit at 3, 8 and 15
        // degrees off the line and died (2026-12-13 fos_beam realm7). Inside the band, leave it the short way:
        // straight out to the side, or back past his shoulder line.
        float const dist = bot->GetExactDist2d(boss);
        float const along = dist * std::cos(side);
        float const lateral = dist * std::sin(side);
        float const halfWidth = boss->GetObjectSize() + bot->GetObjectSize();
        if (inFront && std::fabs(lateral) < halfWidth + 0.5f)
        {
            float const sideStep = halfWidth + 1.5f - std::fabs(lateral);
            float const backStep = along + 2.0f;
            float const newAlong = sideStep < backStep ? along : -2.0f;
            float const newLateral = sideStep < backStep ? std::copysign(halfWidth + 1.5f, lateral) : lateral;
            float const ex = boss->GetPositionX() + newAlong * std::cos(facing) - newLateral * std::sin(facing);
            float const ey = boss->GetPositionY() + newAlong * std::sin(facing) + newLateral * std::cos(facing);
            if (bot->GetExactDist2d(ex, ey) > 1.0f)
                return MoveTo(bot->GetMapId(), ex, ey, boss->GetPositionZ(), false, false, false, true,
                              MovementPriority::MOVEMENT_FORCED);
        }"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new)); print("ok")
