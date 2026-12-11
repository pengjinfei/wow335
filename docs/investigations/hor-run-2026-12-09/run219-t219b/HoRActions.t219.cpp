/*
 * This file is part of the mod-playerbots module for AzerothCore. See AUTHORS file for Copyright
 * information; released under GNU GPL v2 license, redistribute/modify under version 2 of the License,
 * or (at your option) any later version.
 */

#include "HoRActions.h"
#include "HoRTriggers.h"
#include "MgTShared.h"
#include "Playerbots.h"

bool HoREscapeKeepUpAction::Execute(Event /*event*/)
{
    HoREscape const escape = GetHoREscape(bot);
    if (!escape.leader)
        return false;

    float x, y, z;
    GetHoREscapeSpot(bot, escape.leader, x, y, z);
    if (!sPlayerbotAIConfig.LogInGroupOnly)
        LOG_DEBUG("playerbots", "hor-escape bot={} leaderDist={:.1f} lkBehind={:.1f}", bot->GetName(),
                  bot->GetExactDist2d(escape.leader),
                  (bot->GetPositionX() - escape.lichKing->GetPositionX()) +
                      (bot->GetPositionY() - escape.lichKing->GetPositionY()));
    return MoveTo(bot->GetMapId(), x, y, escape.leader->GetPositionZ(), false, false, false, true,
                  MovementPriority::MOVEMENT_COMBAT);
}

bool HoREscapeFormationAction::Execute(Event /*event*/)
{
    HoREscape const escape = GetHoREscape(bot);
    float x, y, z;
    if (!escape.leader || !GetHoREscapeSpot(bot, escape.leader, x, y, z))
        return false;
    bot->UpdateAllowedPositionZ(x, y, z);
    if (!sPlayerbotAIConfig.LogInGroupOnly)
        LOG_DEBUG("playerbots", "hor-escape-formation bot={} dist={:.1f} leaderDist={:.1f}", bot->GetName(),
                  bot->GetExactDist2d(x, y), bot->GetExactDist2d(escape.leader));
    return MoveTo(bot->GetMapId(), x, y, z, false, false, false, true, MovementPriority::MOVEMENT_COMBAT);
}

bool HoRInterruptVolleyAction::Execute(Event /*event*/)
{
    Creature* doctor = GetHoRVolleyCaster(bot);
    // Urgency 0: dedicated interrupts only (kick, wind shear, counterspell), no stuns.
    return doctor && !MagistersTerrace::CastInterrupt(botAI, doctor, 0).empty();
}

bool HoRAbominationBehindAction::Execute(Event /*event*/)
{
    Creature* abomination = GetHoRAbominationFacing(bot);
    if (!abomination)
        return false;
    float const back = Position::NormalizeOrientation(abomination->GetOrientation() + float(M_PI));
    float const reach = abomination->GetCombatReach() + bot->GetCombatReach();
    float x = abomination->GetPositionX() + reach * std::cos(back);
    float y = abomination->GetPositionY() + reach * std::sin(back);
    float z = abomination->GetPositionZ();
    abomination->GetMap()->CheckCollisionAndGetValidCoords(abomination, abomination->GetPositionX(),
                                                          abomination->GetPositionY(), abomination->GetPositionZ(),
                                                          x, y, z);
    bot->UpdateAllowedPositionZ(x, y, z);
    // Clipped onto the bot's own spot: no move would help, let the rotation run.
    if (bot->GetExactDist2d(x, y) < 1.0f)
        return false;
    if (!sPlayerbotAIConfig.LogInGroupOnly)
        LOG_DEBUG("playerbots", "hor-abomination-behind bot={} dist={:.1f} victim={}", bot->GetName(),
                  bot->GetExactDist2d(x, y), abomination->GetVictim() ? abomination->GetVictim()->GetName() : "-");
    // Forced, as a dodge: a combat move waits out the previous one.
    return MoveTo(bot->GetMapId(), x, y, z, false, false, false, true, MovementPriority::MOVEMENT_FORCED);
}

bool HoRWaveStackAction::Execute(Event /*event*/)
{
    float x, y;
    GetHoRWaveStackSpot(bot, x, y);
    float z = bot->GetPositionZ();
    bot->UpdateAllowedPositionZ(x, y, z);
    if (!sPlayerbotAIConfig.LogInGroupOnly)
        LOG_DEBUG("playerbots", "hor-wave-stack bot={} dist={:.1f}", bot->GetName(),
                  bot->GetExactDist2d(HOR_WAVE_STACK_X, HOR_WAVE_STACK_Y));
    return MoveTo(bot->GetMapId(), x, y, z, false, false, false, false, MovementPriority::MOVEMENT_COMBAT);
}
