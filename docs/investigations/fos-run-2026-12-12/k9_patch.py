p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old1 = """            if (InWellOfSouls(bot, wx, wy))
                return false;
"""
new1 = ""
old2 = """            float ex = 0.0f, ey = 0.0f;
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
new2 = """            // Wells do not count here: a well ticks 3k a second, the band 6-8k every half second, and a well beside
            // him shut both the walk in and the way back: the picked player stood 11 yd out and took 5-7 ticks
            // (fos_p3 b2 realm4, fos_k8 realm3 and realm4, all dead). The spot behind him below still avoids them.
            float const ex = boss->GetPositionX() + outs[0][0] * std::cos(facing) - outs[0][1] * std::sin(facing);
            float const ey = boss->GetPositionY() + outs[0][0] * std::sin(facing) + outs[0][1] * std::cos(facing);
            bool const clear = true;
            // Out to the side: wait for the first tick when still on the line, as above.
            if (outs[0][1] != lateral && onLine)
                return true;
"""
for o, n in ((old1, new1), (old2, new2)):
    assert s.count(o) == 1, o[:50]
    s = s.replace(o, n)
open(p, "w").write(s); print("ok")
