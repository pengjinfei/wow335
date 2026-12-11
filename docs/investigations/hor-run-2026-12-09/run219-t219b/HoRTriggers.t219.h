/*
 * This file is part of the mod-playerbots module for AzerothCore. See AUTHORS file for Copyright
 * information; released under GNU GPL v2 license, redistribute/modify under version 2 of the License,
 * or (at your option) any later version.
 */

#ifndef PLAYERBOTS_HORTRIGGERS_H
#define PLAYERBOTS_HORTRIGGERS_H

#include "Trigger.h"

class Player;

enum HoRWaveBosses
{
    NPC_FALRIC = 38112,
    NPC_MARWYN = 38113,
};

// Falric and Marwyn wait in the hall, immune to players, until their own wave (5th and 10th).
enum class HoRWaveBossState
{
    None,     // neither is around (Frostsworn General, the escape)
    Waiting,  // at least one is still waiting for his wave: the fight is spirits only
    Engaged,  // one of them is attackable and fighting
};

HoRWaveBossState GetHoRWaveBossState(Player* bot);

// Wave spirits engage the farthest player (SelectTargetMethod::MaxDistance) and chase in melee, so a spread group drags
// them, and the tank after them, across the hall; the centre plinth and Frostmourne altar then block the healer's sight.
// Players stack on the door side and let the waves come. 35 yd from the centre: inside the 40 yd restart check.
constexpr float HOR_WAVE_STACK_X = 5285.6f;
constexpr float HOR_WAVE_STACK_Y = 1980.8f;
constexpr float HOR_WAVE_STACK_LEAVE = 8.0f;  // back to the stack once this far out
constexpr float HOR_WAVE_STACK_RING = 3.0f;   // melee on a ring around the tank's spot
// Ranged and healers stand back in the door corridor, away from the centre: the spirits fight on the tank, and the
// ghostly priests' Circle of Destruction (72323) hits 10 yd around its target (2.8 members a cast when all stacked, hor
// h219), as do the frost traps and Flamestrikes dropped on the pile. Spots 5 yd apart, the healer in the middle.
constexpr float HOR_WAVE_CENTRE_X = 5309.5f;  // the spirits' circle (route "summoned" entry)
constexpr float HOR_WAVE_CENTRE_Y = 2006.5f;
constexpr float HOR_WAVE_RANGED_BACK = 12.0f;
constexpr float HOR_WAVE_RANGED_SPREAD = 5.0f;

// Where this bot stands during the waves.
void GetHoRWaveStackSpot(Player* bot, float& x, float& y);

class HoRWaveStackTrigger : public Trigger
{
public:
    HoRWaveStackTrigger(PlayerbotAI* ai) : Trigger(ai, "hor wave stack") {}

    bool IsActive() override;
};

// Lich King escape: the Lich King (36954, unkillable, heals back to 75%) walks after the leader, who runs from ice
// wall to ice wall while the walls' summons are killed. Remorseless Winter (69780) is up for the whole run.
enum HoREscapeIds
{
    NPC_ESCAPE_LICH_KING         = 36954,
    NPC_ESCAPE_LEADER_JAINA      = 36955,
    NPC_ESCAPE_LEADER_SYLVANAS   = 37554,
    NPC_RISEN_WITCH_DOCTOR       = 36941,
    NPC_LUMBERING_ABOMINATION    = 37069,
    NPC_RAGING_GHOUL             = 36940,
    SPELL_REMORSELESS_WINTER     = 69780,
    SPELL_WD_VOLLEY              = 70145,  // Shadow Bolt Volley, every 9 s per witch doctor
    SPELL_WD_VOLLEY_H            = 70184,
    HOR_BOSS_LICH_KING           = 2,      // DATA_LICH_KING, the escape's encounter
};

// Every 2 s the Lich King zaps (10k) anyone with (x - lkX) + (y - lkY) > 20: the run heads towards -x/-y.
constexpr float HOR_ESCAPE_ZAP_BEHIND = 20.0f;

struct HoREscape
{
    Creature* lichKing = nullptr;
    Creature* leader = nullptr;
};

// Both are set only while the escape runs (the Lich King's encounter is in progress).
HoREscape GetHoREscape(Player* bot);

// Keep up with the leader and stay clear of the Lich King's back: behind him, or a wall cleared and the leader gone
// on while the bot still stands at the last one.
class HoREscapeKeepUpTrigger : public Trigger
{
public:
    HoREscapeKeepUpTrigger(PlayerbotAI* ai) : Trigger(ai, "hor escape keep up") {}

    bool IsActive() override;
};

// Wall formation. Each wall's summons rise behind the group and each attacks the player nearest to it (JustSummoned:
// SelectNearestPlayer, 1000 threat), which on a ring around the leader was whoever stood furthest back: the priest,
// mage or rogue, the tank 3-10 yd further (hor j219). So while the leader stands at a wall the tank waits 12 yd back
// along her way, the others 2 yd back: out of the summons' first pick, and out of the abominations' 10 yd Vomit Spray
// cone and Cleave once the tank holds them. Spread across the passage; the healer in the middle. Kept while she runs
// too: the last wall's summons rise 1-5 s after she stops, and the group, trailing her by 22 yd (the keep-up's 15/25 yd
// leash), was still on its way in, between them and her (hor l219: first hit on the tank at 2 of 8 last walls).
constexpr float HOR_ESCAPE_TANK_BACK = 12.0f;
constexpr float HOR_ESCAPE_PARTY_BACK = 2.0f;
constexpr float HOR_ESCAPE_SPREAD = 4.0f;
constexpr float HOR_ESCAPE_SPOT_SLACK = 3.0f;  // before the summons engage
constexpr float HOR_ESCAPE_FIGHT_LEAVE = 8.0f; // ranged and healers while fighting

// False without a leader; x/y are this bot's spot behind her, clipped to what she can walk to.
bool GetHoREscapeSpot(Player* bot, Creature* leader, float& x, float& y, float& z);
// A wall summon in combat within 40 yd.
bool HoRWallSummonsEngaged(Player* bot);

// An abomination within 10 yd facing a melee non-tank it is not attacking: its Cleave and Vomit Spray hit its front half.
// At the escape's last walls they killed the rogue in 6 of 8 runs (hor s219b), 92% of the hits with him within 90 deg
// of its facing; "set behind" only watches the bot's own target, a ghoul or doctor beside it.
Creature* GetHoRAbominationFacing(Player* bot);

class HoRAbominationFrontTrigger : public Trigger
{
public:
    HoRAbominationFrontTrigger(PlayerbotAI* ai) : Trigger(ai, "hor abomination front") {}

    bool IsActive() override;
};

class HoREscapeFormationTrigger : public Trigger
{
public:
    HoREscapeFormationTrigger(PlayerbotAI* ai) : Trigger(ai, "hor escape formation") {}

    bool IsActive() override;
};

// A witch doctor within 30 yd casting Shadow Bolt Volley, the escape's largest source of group damage.
Creature* GetHoRVolleyCaster(Player* bot);

class HoRWitchDoctorVolleyTrigger : public Trigger
{
public:
    HoRWitchDoctorVolleyTrigger(PlayerbotAI* ai) : Trigger(ai, "hor witch doctor volley") {}

    bool IsActive() override { return GetHoRVolleyCaster(bot); }
};

// Heroism/Bloodlust once Falric or Marwyn engages. The generic boost trigger fires on "balance", which
// against a single 5-man boss never drops to its 50% threshold (Falric: 5x80 against 3x82), so on the
// boss itself it never casts.
class HoRWaveBossBoostTrigger : public Trigger
{
public:
    HoRWaveBossBoostTrigger(PlayerbotAI* ai) : Trigger(ai, "hor wave boss boost") {}

    bool IsActive() override;
};

#endif
