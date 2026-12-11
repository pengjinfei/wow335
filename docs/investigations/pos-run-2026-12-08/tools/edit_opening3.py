from pathlib import Path
d = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Strategy"
h = d / "ThreatStrategy.h"; c = d / "ThreatStrategy.cpp"
s = h.read_text()
a = "    std::unordered_map<ObjectGuid, uint32> firstSeen;  // attacker -> when this bot first weighed such a spell with it there\n"
assert s.count(a) == 1
h.write_text(s.replace(a, a + "    uint32 combatStart = 0;\n"))
s = c.read_text()
a = """    uint32 const now = getMSTime();
    std::unordered_map<ObjectGuid, uint32> seen;"""
b = """    uint32 const now = getMSTime();
    // Only the opening of a fight: a mob joining a fight already going is left alone. Gating every fresh add kept the mage
    // off Blizzard through the Utgarde Pinnacle gauntlet, where adds keep coming (Blizzard 13 -> 3 casts in its first
    // 1000 s, xd5 realm 2 against xd1), and the run stalled after a death there.
    if (!bot->IsInCombat())
        combatStart = 0;
    else if (!combatStart)
        combatStart = now;
    if (combatStart && getMSTimeDiff(combatStart, now) >= OPENING_MS)
    {
        firstSeen.clear();
        return 1.0f;
    }
    std::unordered_map<ObjectGuid, uint32> seen;"""
assert s.count(a) == 1
c.write_text(s.replace(a, b)); print("ok")
