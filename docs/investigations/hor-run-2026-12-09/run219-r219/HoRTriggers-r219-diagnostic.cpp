/*
 * This file is part of the mod-playerbots module for AzerothCore. See AUTHORS file for Copyright
 * information; released under GNU GPL v2 license, redistribute/modify under version 2 of the License,
 * or (at your option) any later version.
 */

#include "HoRTriggers.h"
#include "InstanceScript.h"
#include "Playerbots.h"
#include "Timer.h"

#include <unordered_map>

HoRWaveBossState GetHoRWaveBossState(Player* bot)
{
    HoRWaveBossState state = HoRWaveBossState::None;
    for (uint32 entry : { NPC_FALRIC, NPC_MARWYN })
    {
        Creature* boss = bot->FindNearestCreature(entry, 150.0f);
        if (!boss || !boss->IsAlive())
            continue;
        if (!boss->IsImmuneToPC() && boss->IsInCombat())
            return HoRWaveBossState::Engaged;
        state = HoRWaveBossState::Waiting;
    }
    return state;
}

Creature* GetHoRVolleyCaster(Player* bot)
{
    std::list<Creature*> doctors;
    bot->GetCreatureListWithEntryInGrid(doctors, NPC_RISEN_WITCH_DOCTOR, 30.0f);
    Creature* best = nullptr;
    for (Creature* doctor : doctors)
    {
        Spell* spell = doctor->IsAlive() ? doctor->GetCurrentSpell(CURRENT_GENERIC_SPELL) : nullptr;
        if (!spell || (spell->m_spellInfo->Id != SPELL_WD_VOLLEY && spell->m_spellInfo->Id != SPELL_WD_VOLLEY_H))
            continue;
        if (!best || bot->GetExactDist2d(doctor) < bot->GetExactDist2d(best))
            best = doctor;
    }
    return best;
}

HoREscape GetHoREscape(Player* bot)
{
    HoREscape escape;
    // The run starts at the gossip, which sets the Lich King's encounter in progress. Not his being in combat: he
    // fights the leader through the confrontation before it, and keeping up with her as she walked to her escape post
    // pulled the group's leader off the route's wait at the trigger, so no one ever talked to her (hor e219: 7 of 8).
    InstanceScript* instance = bot->GetInstanceScript();
    if (!instance || instance->GetBossState(HOR_BOSS_LICH_KING) != IN_PROGRESS)
        return escape;
    Creature* lichKing = bot->FindNearestCreature(NPC_ESCAPE_LICH_KING, 200.0f);
    if (!lichKing || !lichKing->IsAlive())
        return escape;

    Creature* leader = bot->FindNearestCreature(NPC_ESCAPE_LEADER_JAINA, 250.0f);
    if (!leader)
        leader = bot->FindNearestCreature(NPC_ESCAPE_LEADER_SYLVANAS, 250.0f);
    if (!leader || !leader->IsAlive())
        return escape;

    escape.lichKing = lichKing;
    escape.leader = leader;
    return escape;
}

bool GetHoREscapeSpot(Player* bot, Creature* leader, float& x, float& y, float& z)
{
    if (!leader)
        return false;

    // Back along her way: she faces on towards the next wall.
    float const back = Position::NormalizeOrientation(leader->GetOrientation() + float(M_PI));
    float const across = Position::NormalizeOrientation(back + float(M_PI) / 2.0f);
    float behind = HOR_ESCAPE_PARTY_BACK;
    float side = 0.0f;
    if (PlayerbotAI::IsTank(bot))
        behind = HOR_ESCAPE_TANK_BACK;
    else if (!PlayerbotAI::IsHeal(bot))
    {
        int rank = 0;
        if (Group* group = bot->GetGroup())
            for (GroupReference* ref = group->GetFirstMember(); ref; ref = ref->next())
            {
                Player* member = ref->GetSource();
                if (member == bot)
                    break;
                if (member && !PlayerbotAI::IsTank(member) && !PlayerbotAI::IsHeal(member))
                    ++rank;
            }
        side = float(rank / 2 + 1) * (rank % 2 ? -1.0f : 1.0f) * HOR_ESCAPE_SPREAD;
    }

    x = leader->GetPositionX() + behind * std::cos(back) + side * std::cos(across);
    y = leader->GetPositionY() + behind * std::sin(back) + side * std::sin(across);
    z = leader->GetPositionZ();
    // Clip to the passage: a spot inside its walls would be walked at forever.
    leader->GetMap()->CheckCollisionAndGetValidCoords(leader, leader->GetPositionX(), leader->GetPositionY(),
                                                      leader->GetPositionZ(), x, y, z);
    return true;
}

bool HoRWallSummonsEngaged(Player* bot)
{
    for (uint32 entry : { NPC_RISEN_WITCH_DOCTOR, NPC_LUMBERING_ABOMINATION, NPC_RAGING_GHOUL })
        if (Creature* add = bot->FindNearestCreature(entry, 40.0f, true))
            if (add->IsInCombat())
                return true;
    return false;
}

// DIAGNOSTIC (hor r219 diag): why the formation stops firing for a stranded mage at the last wall. Revert before commit.
static void HoRFormationDiag(Player* bot, char const* why, float dist, float slack)
{
    if (sPlayerbotAIConfig.LogInGroupOnly || PlayerbotAI::IsTank(bot))
        return;
    thread_local std::unordered_map<uint64, uint32> last;
    uint32 const now = getMSTime();
    uint32& prev = last[bot->GetGUID().GetRawValue()];
    if (prev && getMSTimeDiff(prev, now) < 1000)
        return;
    prev = now;
    Creature* lk = bot->FindNearestCreature(NPC_ESCAPE_LICH_KING, 1000.0f);
    Creature* jaina = bot->FindNearestCreature(NPC_ESCAPE_LEADER_JAINA, 1000.0f);
    InstanceScript* instance = bot->GetInstanceScript();
    LOG_DEBUG("playerbots", "hor-formation-diag ms={} bot={} why={} dist={:.1f} slack={:.1f} lkDist={:.1f} lkAlive={} "
              "leaderDist={:.1f} state={} ranged={} heal={} engaged={} pos={:.1f},{:.1f}",
              now, bot->GetName(), why, dist, slack, lk ? bot->GetExactDist2d(lk) : -1.0f, lk && lk->IsAlive(),
              jaina ? bot->GetExactDist2d(jaina) : -1.0f,
              instance ? int(instance->GetBossState(HOR_BOSS_LICH_KING)) : -1, PlayerbotAI::IsRanged(bot),
              PlayerbotAI::IsHeal(bot), HoRWallSummonsEngaged(bot), bot->GetPositionX(), bot->GetPositionY());
}

bool HoREscapeFormationTrigger::IsActive()
{
    HoREscape const escape = GetHoREscape(bot);
    float x, y, z;
    if (!escape.leader || !GetHoREscapeSpot(bot, escape.leader, x, y, z))
    {
        HoRFormationDiag(bot, "no-escape", -1.0f, 0.0f);
        return false;
    }

    float slack = HOR_ESCAPE_SPOT_SLACK;
    if (HoRWallSummonsEngaged(bot))
    {
        // Once they are here the tank and melee fight them; ranged and healers keep their distance.
        if (PlayerbotAI::IsTank(bot) || (!PlayerbotAI::IsRanged(bot) && !PlayerbotAI::IsHeal(bot)))
        {
            HoRFormationDiag(bot, "melee-engaged", bot->GetExactDist2d(x, y), 0.0f);
            return false;
        }
        slack = HOR_ESCAPE_FIGHT_LEAVE;
    }
    HoRFormationDiag(bot, "spot", bot->GetExactDist2d(x, y), slack);
    return bot->GetExactDist2d(x, y) > slack;
}

bool HoREscapeKeepUpTrigger::IsActive()
{
    HoREscape const escape = GetHoREscape(bot);
    if (!escape.lichKing)
        return false;

    float const behind = (bot->GetPositionX() - escape.lichKing->GetPositionX()) +
                         (bot->GetPositionY() - escape.lichKing->GetPositionY());
    if (behind > HOR_ESCAPE_ZAP_BEHIND - 8.0f)
        return true;

    float const leaderDist = bot->GetExactDist2d(escape.leader);
    // Fight each wall's summons at the leader's wall, as players do: they follow whoever they fight. Meeting them on the
    // way left the group 40-135 yd behind her, split, and in the Lich King's Remorseless Winter (hor f219 realms 1, 6).
    if (leaderDist > 25.0f)
        return true;

    // Summons of the current wall still up nearby: fight them here.
    for (uint32 entry : { NPC_RISEN_WITCH_DOCTOR, NPC_LUMBERING_ABOMINATION, NPC_RAGING_GHOUL })
        if (Creature* add = bot->FindNearestCreature(entry, 30.0f, true))
            if (add->IsInCombat())
                return false;

    return leaderDist > 15.0f;
}

bool HoRWaveStackTrigger::IsActive()
{
    if (!bot->IsInCombat() || !bot->IsAlive() || GetHoRWaveBossState(bot) == HoRWaveBossState::None)
        return false;
    float x, y;
    GetHoRWaveStackSpot(bot, x, y);
    return bot->GetExactDist2d(x, y) > HOR_WAVE_STACK_LEAVE;
}

void GetHoRWaveStackSpot(Player* bot, float& x, float& y)
{
    x = HOR_WAVE_STACK_X;
    y = HOR_WAVE_STACK_Y;
    if (PlayerbotAI::IsTank(bot))
        return;
    if (!PlayerbotAI::IsRanged(bot) && !PlayerbotAI::IsHeal(bot))
    {
        PlayerbotAI* botAI = GET_PLAYERBOT_AI(bot);
        float const angle = float(botAI ? botAI->GetGroupSlotIndex(bot) : 0) * 1.256637f;
        x += HOR_WAVE_STACK_RING * std::cos(angle);
        y += HOR_WAVE_STACK_RING * std::sin(angle);
        return;
    }

    // Away from the hall's centre, then across: the healer in the middle, other ranged alternating sides.
    float const dx = HOR_WAVE_STACK_X - HOR_WAVE_CENTRE_X, dy = HOR_WAVE_STACK_Y - HOR_WAVE_CENTRE_Y;
    float const len = std::sqrt(dx * dx + dy * dy);
    float const ux = dx / len, uy = dy / len;
    float side = 0.0f;
    if (!PlayerbotAI::IsHeal(bot))
    {
        int rank = 0;
        if (Group* group = bot->GetGroup())
            for (GroupReference* ref = group->GetFirstMember(); ref; ref = ref->next())
            {
                Player* member = ref->GetSource();
                if (member == bot)
                    break;
                if (member && !PlayerbotAI::IsTank(member) && !PlayerbotAI::IsHeal(member) &&
                    PlayerbotAI::IsRanged(member))
                    ++rank;
            }
        side = float(rank / 2 + 1) * (rank % 2 ? -1.0f : 1.0f);
    }
    x += ux * HOR_WAVE_RANGED_BACK - uy * side * HOR_WAVE_RANGED_SPREAD;
    y += uy * HOR_WAVE_RANGED_BACK + ux * side * HOR_WAVE_RANGED_SPREAD;
}

bool HoRWaveBossBoostTrigger::IsActive()
{
    if (bot->getClass() != CLASS_SHAMAN || !bot->IsInCombat())
        return false;
    if (bot->HasAura(57723) || bot->HasAura(57724))  // Exhaustion / Sated
        return false;
    return GetHoRWaveBossState(bot) == HoRWaveBossState::Engaged;
}
