root = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/"
def edit(name, old, new):
    p = root + name; s = open(p).read()
    assert s.count(old) == 1, (name, old[:60])
    open(p, "w").write(s.replace(old, new))

# M: no flee in the storm phase (fought the stack move: healer 2-4 yd for 8 s, no cast-time heal, died).
edit("FoSMultipliers.cpp",
"""    if (bot->HasAura(SPELL_CORRUPT_SOUL))
    {""",
"""    // In his storm phase everyone stacks on him (see BronjahmGroupPositionAction). Flee pushed a healer back out of
    // melee each time the stack move brought him in: 2-4 yd to and fro for 8 s, no cast-time heal, dead from 50%
    // to Magic's Bane (2026-12-13 fos_k2 realm5).
    if (BronjahmStormPhase(boss) && dynamic_cast<FleeAction*>(action))
        return 0.0f;

    if (bot->HasAura(SPELL_CORRUPT_SOUL))
    {""")

# Temporary diagnostic: why the picked player barely moves once the sweep starts (fos_k2: one OK, then FAILED).
edit("FoSActions.cpp",
"""        if (bot->GetExactDist2d(x, y) > 2.5f)
            return MoveTo(bot->GetMapId(), x, y, boss->GetPositionZ(), false, false, false, true,
                          MovementPriority::MOVEMENT_FORCED);
    }
""",
"""        bool moved = false;
        if (bot->GetExactDist2d(x, y) > 2.5f)
            moved = MoveTo(bot->GetMapId(), x, y, boss->GetPositionZ(), false, false, false, true,
                           MovementPriority::MOVEMENT_FORCED);
        LastMovement const& last = AI_VALUE(LastMovement&, "last movement");
        LOG_INFO("playerbots",
                 "fos-wail-diag ms={} bot={} casting={} picked={} self_picked={} dist={:.1f} side={:.0f} "
                 "to_dist={:.1f} moved={} moving={} can_move={} spell={} last_pri={} last_wait={}",
                 getMSTime(), bot->GetName(), casting, picked ? picked->GetName() : "-",
                 bot->HasAura(SPELL_WAILING_SOULS_TARGETING), bot->GetExactDist2d(boss), side * 180 / M_PI,
                 bot->GetExactDist2d(x, y), moved, bot->isMoving(), botAI->CanMove(),
                 bot->GetCurrentSpell(CURRENT_GENERIC_SPELL) ? bot->GetCurrentSpell(CURRENT_GENERIC_SPELL)->m_spellInfo->Id : 0,
                 uint32(last.priority), int32(last.lastdelayTime + last.msTime) - int32(getMSTime()));
        if (moved)
            return true;
    }
""")
print("ok")
