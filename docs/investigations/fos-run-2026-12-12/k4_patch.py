p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
edits = [
("""            float const sideStep = halfWidth + 1.5f - std::fabs(lateral);
            float const backStep = along + 2.0f;
            float const newAlong = sideStep < backStep ? along : -2.0f;
            float const newLateral = sideStep < backStep ? std::copysign(halfWidth + 1.5f, lateral) : lateral;""",
"""            // 3 yd past the edge: the band turns after whoever it is turning towards, at his distance times 6
            // degrees a second, and a healer 1.5 yd past it kept the edge on him for 6 ticks (fos_k3 realm3).
            float const sideStep = halfWidth + 3.0f - std::fabs(lateral);
            float const backStep = along + 2.0f;
            float const newAlong = sideStep < backStep ? along : -2.0f;
            float const newLateral = sideStep < backStep ? std::copysign(halfWidth + 3.0f, lateral) : lateral;"""),
("""        if (moved)
            return true;
    }
""",
"""        // In his front half while the beam sweeps, keep the tick even when MoveTo refused the new point (the last
        // move is still running): a cast-time spell in that tick stops the bot where the band reaches it.
        if (moved || (inFront && !casting))
            return true;
    }
"""),
]
for old, new in edits:
    assert s.count(old) == 1, old[:50]
    s = s.replace(old, new)
open(p, "w").write(s); print("ok")
