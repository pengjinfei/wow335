root = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/"
def edit(name, old, new):
    p = root + name; s = open(p).read()
    assert s.count(old) == 1, (name, old[:60])
    open(p, "w").write(s.replace(old, new))

edit("FoSTriggers.h", "    NPC_SOULGUARD_REAPER = 36499,", "    NPC_SOULGUARD_REAPER = 36499,\n    NPC_WELL_OF_SOULS = 36536,")

edit("FoSActions.cpp", "bool DevourerOfSoulsAction::Execute(Event /*event*/)", """// Well of Souls (36536, unselectable, NullCreatureAI): its aura ticks 70323 every second on everyone within 4 yd
// plus their own size. The generic avoid aoe never moved anyone out of it: up to 124k a run in it, and two deaths
// when the whole group went behind him for Wailing Souls into one (2026-12-13 fos_k7 realm7).
static bool InWellOfSouls(Player* bot, float x, float y)
{
    std::list<Creature*> wells;
    bot->GetCreatureListWithEntryInGrid(wells, NPC_WELL_OF_SOULS, 50.0f);
    for (Creature* well : wells)
        if (well->IsAlive() && well->GetExactDist2d(x, y) < 4.0f + bot->GetObjectSize() + 1.0f)
            return true;
    return false;
}

bool DevourerOfSoulsAction::Execute(Event /*event*/)""")

# Wailing: picked player's walk-in spot, K3 exit and K2 spot all keep out of wells; K2 also stops a running cast.
edit("FoSActions.cpp", """            if (in <= 4.0f)
                return true;
            float const a = boss->GetAngle(bot);
            return MoveTo(bot->GetMapId(), boss->GetPositionX() + 3.0f * std::cos(a),
                          boss->GetPositionY() + 3.0f * std::sin(a), boss->GetPositionZ(), false, false, false, true,
                          MovementPriority::MOVEMENT_FORCED);""", """            if (in <= 4.0f)
                return true;
            float const a = boss->GetAngle(bot);
            float const wx = boss->GetPositionX() + 3.0f * std::cos(a);
            float const wy = boss->GetPositionY() + 3.0f * std::sin(a);
            if (InWellOfSouls(bot, wx, wy))
                return false;
            return MoveTo(bot->GetMapId(), wx, wy, boss->GetPositionZ(), false, false, false, true,
                          MovementPriority::MOVEMENT_FORCED);""")

edit("FoSActions.cpp", """            float const sideStep = halfWidth + 3.0f - std::fabs(lateral);
            float const backStep = along + 2.0f;
            float const newAlong = sideStep < backStep ? along : -2.0f;
            float const newLateral = sideStep < backStep ? std::copysign(halfWidth + 3.0f, lateral) : lateral;
            float const ex = boss->GetPositionX() + newAlong * std::cos(facing) - newLateral * std::sin(facing);
            float const ey = boss->GetPositionY() + newAlong * std::sin(facing) + newLateral * std::cos(facing);
            if (bot->GetExactDist2d(ex, ey) > 1.0f)""", """            float const sideStep = halfWidth + 3.0f - std::fabs(lateral);
            float const backStep = along + 2.0f;
            // The short way first, then the other one, then out on the far side; skip any that ends in a well.
            float const outs[3][2] = {
                {sideStep < backStep ? along : -2.0f,
                 sideStep < backStep ? std::copysign(halfWidth + 3.0f, lateral) : lateral},
                {sideStep < backStep ? -2.0f : along,
                 sideStep < backStep ? lateral : std::copysign(halfWidth + 3.0f, lateral)},
                {along, -std::copysign(halfWidth + 3.0f, lateral)}};
            float ex = 0.0f, ey = 0.0f;
            bool clear = false;
            for (auto const& o : outs)
            {
                ex = boss->GetPositionX() + o[0] * std::cos(facing) - o[1] * std::sin(facing);
                ey = boss->GetPositionY() + o[0] * std::sin(facing) + o[1] * std::cos(facing);
                if ((clear = !InWellOfSouls(bot, ex, ey)))
                    break;
            }
            if (clear && bot->GetExactDist2d(ex, ey) > 1.0f)""")

edit("FoSActions.cpp", """        float const radius = inFront ? std::max(bot->GetExactDist2d(boss), 7.0f) : 6.0f;
        float const behind = inFront
            ? Position::NormalizeOrientation(facing + side + std::copysign(M_PI / 3, side))
            : Position::NormalizeOrientation(facing + M_PI);
        float const x = boss->GetPositionX() + radius * std::cos(behind);
        float const y = boss->GetPositionY() + radius * std::sin(behind);""", """        float radius = inFront ? std::max(bot->GetExactDist2d(boss), 7.0f) : 6.0f;
        float const behind0 = inFront
            ? Position::NormalizeOrientation(facing + side + std::copysign(M_PI / 3, side))
            : Position::NormalizeOrientation(facing + M_PI);
        float behind = behind0;
        // Behind him, but not in a well: 30 and 60 degrees either way, then 5 yd further out.
        for (float r : {radius, radius + 5.0f})
        {
            bool found = false;
            for (float turn : {0.0f, 0.524f, -0.524f, 1.047f, -1.047f})
            {
                float const a = Position::NormalizeOrientation(behind0 + turn);
                if (!InWellOfSouls(bot, boss->GetPositionX() + r * std::cos(a), boss->GetPositionY() + r * std::sin(a)))
                {
                    behind = a;
                    radius = r;
                    found = true;
                    break;
                }
            }
            if (found)
                break;
        }
        float const x = boss->GetPositionX() + radius * std::cos(behind);
        float const y = boss->GetPositionY() + radius * std::sin(behind);""")

edit("FoSActions.cpp", """        bool moved = false;
        if (bot->GetExactDist2d(x, y) > 2.5f)
            moved = MoveTo(""", """        bool moved = false;
        if (bot->GetExactDist2d(x, y) > 2.5f)
        {
            // In front, a cast already running holds the bot where the band reaches it (fos_k7 realm8: 4 s, 3 ticks).
            if (inFront && !casting && bot->IsNonMeleeSpellCast(false))
                bot->InterruptNonMeleeSpells(false);
            moved = MoveTo(""")
edit("FoSActions.cpp", """                           MovementPriority::MOVEMENT_FORCED);
        // In his front half while the beam sweeps""", """                           MovementPriority::MOVEMENT_FORCED);
        }
        // In his front half while the beam sweeps""")

# Outside Wailing Souls: step out of a well, the short way.
edit("FoSActions.cpp", """    Aura* aura = botAI->GetAura("mirrored soul", boss);
    bool hasAura = aura;""", """    if (InWellOfSouls(bot, bot->GetPositionX(), bot->GetPositionY()))
    {
        std::list<Creature*> wells;
        bot->GetCreatureListWithEntryInGrid(wells, NPC_WELL_OF_SOULS, 15.0f);
        Creature* well = nullptr;
        for (Creature* w : wells)
            if (w->IsAlive() && (!well || bot->GetExactDist2d(w) < bot->GetExactDist2d(well)))
                well = w;
        if (well)
        {
            float const out = 4.0f + bot->GetObjectSize() + 2.0f;
            float const away = well->GetAngle(bot);
            for (float turn : {0.0f, 0.785f, -0.785f, 1.571f, -1.571f, 2.356f, -2.356f, 3.142f})
            {
                float const x = well->GetPositionX() + out * std::cos(away + turn);
                float const y = well->GetPositionY() + out * std::sin(away + turn);
                if (InWellOfSouls(bot, x, y) || !bot->IsWithinLOS(x, y, bot->GetPositionZ()))
                    continue;
                return MoveTo(bot->GetMapId(), x, y, bot->GetPositionZ(), false, false, false, true,
                              MovementPriority::MOVEMENT_FORCED);
            }
        }
    }

    Aura* aura = botAI->GetAura("mirrored soul", boss);
    bool hasAura = aura;""")
print("ok")
