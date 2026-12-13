"""J (apply after fos_wail ends): in Bronjahm's storm phase everyone stands inside 10 yd; fragments come to him.
Replaces G (healer/tank only)."""
root = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/"

def edit(name, old, new):
    p = root + name; s = open(p).read()
    assert s.count(old) == 1, (name, old[:60])
    open(p, "w").write(s.replace(old, new))

edit("FoSActions.cpp",
"""        // Only the damage dealers stay out for a Corrupted Soul: a healer held out by it took 4-10 storm ticks a run
        // while nobody had feared him (2026-11/12 FoS runs).
        if (bot->GetExactDist2d(boss) > maxMovement && (!activeSoulExists || !PlayerbotAI::IsDps(bot)) &&
            (hasAura || BronjahmStormPhase(boss)))""",
"""        // Everyone, fragment or not: the fragments walk to him, into the circle. Damage dealers held out by one took
        // the storm plus Magic's Bane and died from full health in about 3 s (2026-12-12 fos_cone realm4, fos_tremor
        // realm3); a healer held out took 4-10 ticks a run.
        if (bot->GetExactDist2d(boss) > maxMovement && (hasAura || BronjahmStormPhase(boss)))""")

edit("FoSActions.cpp",
"""            // The skull alone did not move everyone: in run1125 a fragment walked into Bronjahm with 40k damage
            // on it. Damage dealers attack it directly; the tank keeps Bronjahm.
            if (botAI->IsDps(bot) && AI_VALUE(Unit*, "current target") != unit)""",
"""            // In his storm phase melee wait for it inside the circle: it is walking to him, and chasing it out
            // means standing in the storm.
            Unit* boss = FindThreatTarget(bot, "bronjahm");
            if (BronjahmStormPhase(boss) && !botAI->IsRanged(bot) && unit->GetExactDist2d(boss) > 10.0f)
                break;

            // The skull alone did not move everyone: in run1125 a fragment walked into Bronjahm with 40k damage
            // on it. Damage dealers attack it directly; the tank keeps Bronjahm.
            if (botAI->IsDps(bot) && AI_VALUE(Unit*, "current target") != unit)""")

edit("FoSMultipliers.cpp",
"""    if (fragment && PlayerbotAI::IsDps(bot) && dynamic_cast<BronjahmGroupPositionAction*>(action))
        return 0.0f;""",
"""    // Not in his storm phase: then the position action only brings people into the circle (see it).
    if (fragment && PlayerbotAI::IsDps(bot) && dynamic_cast<BronjahmGroupPositionAction*>(action) &&
        !BronjahmStormPhase(FindThreatTarget(bot, "bronjahm")))
        return 0.0f;""")
print("ok")
