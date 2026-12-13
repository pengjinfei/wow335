p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old1 = """        // Only worth it when the side is the short way out; backwards out of the band works whichever way it turns.
        if (inFront && !casting && std::fabs(side) < 1.5f * M_PI / 180.0f &&
            dist * std::cos(side) > boss->GetObjectSize() + bot->GetObjectSize() + 1.0f)
            return true;
"""
new1 = """        // Only worth it when the way out is to the side (see below); backwards works whichever way it turns.
        bool const onLine = inFront && !casting && std::fabs(side) < 1.5f * M_PI / 180.0f;
"""
old2 = """            float ex = 0.0f, ey = 0.0f;
            bool clear = false;
            for (auto const& o : outs)
            {
                ex = boss->GetPositionX() + o[0] * std::cos(facing) - o[1] * std::sin(facing);
                ey = boss->GetPositionY() + o[0] * std::sin(facing) + o[1] * std::cos(facing);
                if ((clear = !InWellOfSouls(bot, ex, ey)))
                    break;
            }
"""
new2 = """            float ex = 0.0f, ey = 0.0f;
            bool clear = false;
            bool sideways = false;
            for (auto const& o : outs)
            {
                ex = boss->GetPositionX() + o[0] * std::cos(facing) - o[1] * std::sin(facing);
                ey = boss->GetPositionY() + o[0] * std::sin(facing) + o[1] * std::cos(facing);
                if ((clear = !InWellOfSouls(bot, ex, ey)))
                {
                    sideways = o[1] != lateral;
                    break;
                }
            }
            // Out to the side, wait for the first tick when still on the line, as above; with a well behind him the
            // short way back was shut and the picked rogue ran the way the beam turned (fos_p3 b2 realm4, dead).
            if (clear && sideways && onLine)
                return true;
"""
for o, n in ((old1, new1), (old2, new2)):
    assert s.count(o) == 1, o[:50]
    s = s.replace(o, n)
open(p, "w").write(s); print("ok")
