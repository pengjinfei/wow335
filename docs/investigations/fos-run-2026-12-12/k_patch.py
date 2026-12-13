p = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/FoSActions.cpp"
s = open(p).read()
i = s.index("        // 68912 is a channel that tracks its target:")
j = s.index("    Aura* aura = botAI->GetAura(\"mirrored soul\", boss);")
new = """        // 68912 is a channel that tracks its target: until the cast ends he turns to whoever he picked, and the beam
        // starts there. So during the cast "behind him" is the side away from that player, wherever they go; going by
        // his current facing sent everyone, the picked player too, to one spot that he then turned to (2026-12-13
        // fos_tremor realm5 wipe: all five in front when the sweep began).
        bool const casting = boss->FindCurrentSpellBySpellId(SPELL_WAILING_SOULS);
        Unit* picked = nullptr;
        if (casting)
            if (Group* group = bot->GetGroup())
                for (GroupReference* ref = group->GetFirstMember(); ref && !picked; ref = ref->next())
                    if (Player* member = ref->GetSource(); member && member->HasAura(SPELL_WAILING_SOULS_TARGETING))
                        picked = member;

        // He keeps turning to the picked player: nothing to gain by moving until the sweep starts.
        if (picked == bot)
            return false;

        float const facing = picked ? boss->GetAngle(picked) : boss->GetOrientation();

        // From in front, the straight line to behind him runs along the beam: go round the side first.
        float const rel = Position::NormalizeOrientation(boss->GetAngle(bot) - facing);
        float const side = rel > M_PI ? rel - 2 * M_PI : rel;
        float const behind = std::fabs(side) < M_PI / 2
            ? Position::NormalizeOrientation(facing + std::copysign(2 * M_PI / 3, side))
            : Position::NormalizeOrientation(facing + M_PI);
        float const x = boss->GetPositionX() + 6.0f * std::cos(behind);
        float const y = boss->GetPositionY() + 6.0f * std::sin(behind);
        // FORCED: at COMBAT, MoveTo refused each new point until the last move's time ran out, while a cast had
        // already stopped that move; three players stood still in the sweep (2026-12-13 fos_wail realm7).
        if (bot->GetExactDist2d(x, y) > 2.5f)
            return MoveTo(bot->GetMapId(), x, y, boss->GetPositionZ(), false, false, false, true,
                          MovementPriority::MOVEMENT_FORCED);
    }

"""
s = s[:i] + new + s[j:]
open(p, "w").write(s); print("ok")
