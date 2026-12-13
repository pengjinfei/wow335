p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
old = s[s.index("            // The short way first, then the other one, then out on the far side; skip any that ends in a well.\n"):s.index("            if (clear && bot->GetExactDist2d(ex, ey) > 1.0f)")]
new = """            float const newAlong = sideStep < backStep ? along : -2.0f;
            float const newLateral = sideStep < backStep ? std::copysign(halfWidth + 3.0f, lateral) : lateral;
            // Wells do not count here: a well ticks 3k a second, the band 6-8k every half second, and a well beside
            // him shut both the walk in and the way back: the picked player stood 11 yd out and took 5-7 ticks
            // (fos_p3 b2 realm4, fos_k8 realm3 and realm4, all dead). The spot behind him below still avoids them.
            float const ex = boss->GetPositionX() + newAlong * std::cos(facing) - newLateral * std::sin(facing);
            float const ey = boss->GetPositionY() + newAlong * std::sin(facing) + newLateral * std::cos(facing);
            // Out to the side: wait for the first tick when still on the line, as above.
            if (newLateral != lateral && onLine)
                return true;
"""
s = s.replace(old, new).replace("            if (clear && bot->GetExactDist2d(ex, ey) > 1.0f)", "            if (bot->GetExactDist2d(ex, ey) > 1.0f)")
open(p, "w").write(s); print("ok")
