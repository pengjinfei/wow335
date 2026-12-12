root = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/"
def edit(name, old, new):
    p = root + name; s = open(p).read()
    assert s.count(old) == 1, (name, old[:60])
    open(p, "w").write(s.replace(old, new))

edit("FoSTriggers.cpp", """        if (reaper->IsAlive() && reaper->IsInCombat() && reaper->GetExactDist2d(x, y) < REAPER_NOVA_RADIUS + margin)""",
"""        // One that is on the bot follows him: stepping away only drags it off the tank (fos_k7 realm4, 50 yd, dead).
        if (reaper->IsAlive() && reaper->IsInCombat() && reaper->GetVictim() != bot &&
            reaper->GetExactDist2d(x, y) < REAPER_NOVA_RADIUS + margin)""")

edit("FoSActions.cpp", """    Creature* reaper = bot->FindNearestCreature(NPC_SOULGUARD_REAPER, REAPER_NOVA_RADIUS + 2.0f);
    if (!reaper)
        return false;
""", """    std::list<Creature*> reapers;
    bot->GetCreatureListWithEntryInGrid(reapers, NPC_SOULGUARD_REAPER, REAPER_NOVA_RADIUS + 2.0f);
    Creature* reaper = nullptr;
    for (Creature* r : reapers)
        if (r->IsAlive() && r->IsInCombat() && r->GetVictim() != bot &&
            (!reaper || bot->GetExactDist2d(r) < bot->GetExactDist2d(reaper)))
            reaper = r;
    if (!reaper)
        return false;
    // Stay where the tank can be healed from: a healer stepped back to 30 yd, out of his sight on the ramp, and the
    // tank died on 70% of her mana (fos_k7 realm5).
    Unit* tank = AI_VALUE(Unit*, "main tank");
""")
edit("FoSActions.cpp", """        if (ReaperNovaReaches(bot, x, y, 2.5f) || !bot->IsWithinLOS(x, y, bot->GetPositionZ()))
            continue;""", """        if (ReaperNovaReaches(bot, x, y, 2.5f) || !bot->IsWithinLOS(x, y, bot->GetPositionZ()))
            continue;
        if (tank && tank != bot &&
            (tank->GetExactDist2d(x, y) > 28.0f ||
             !tank->IsWithinLOS(x, y, bot->GetPositionZ() + bot->GetCollisionHeight())))
            continue;""")
print("ok")
