// Isolated policy test. The real class declaration and method body are injected by check.py.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <type_traits>
#include <unordered_map>
#include <vector>

using uint32 = std::uint32_t;
using ObjectGuid = int;
using GuidVector = std::vector<ObjectGuid>;
constexpr int EFFECT_0 = 0;
struct Unit
{
    bool alive = true, inWorld = true, sameMap = true, samePhase = true, combat = true;
    bool attackable = true, visible = true, assist = true;
    float distance = 0;
    bool IsAlive() const { return alive; }
    bool IsInCombat() const { return combat; }
};
struct Player : Unit
{
    bool IsInMap(Unit const* unit) const { return unit->inWorld && unit->sameMap; }
    bool InSamePhase(Unit const* unit) const { return unit->samePhase; }
    float GetExactDist(Unit const* unit) const { return unit->distance; }
    bool IsValidAttackTarget(Unit const* unit) const { return unit->attackable; }
    bool IsWithinLOSInMap(Unit const* unit) const { return unit->visible; }
};
struct PlayerbotAI
{
    Player* player;
    Unit* current = nullptr;
    GuidVector attackers;
    std::unordered_map<int, Unit*> units;
    uint32 spellId = 48819;
    bool parentUseful = true;
    int resolved = 0;
    Unit* GetUnit(int id) { ++resolved; return units.contains(id) ? units[id] : nullptr; }
    template<class T> T Get(char const*)
    {
        if constexpr (std::is_same_v<T, Unit*>) return current;
        else if constexpr (std::is_same_v<T, GuidVector>) return attackers;
        else return spellId;
    }
};
struct Effect
{
    float radius = 8;
    float CalcRadius(Player*) const { return radius; }
};
struct SpellInfo { Effect Effects[1]; } info;
struct SpellMgr { SpellInfo const* GetSpellInfo(uint32 id) { return id ? &info : nullptr; } } manager;
auto* sSpellMgr = &manager;
#define AI_VALUE(type, name) botAI->Get<type>(name)
#define AI_VALUE2(type, name, qualifier) botAI->Get<type>(name)
#define LOG_TRACE(...) do {} while (false)
namespace ai::paladin { bool IsTribunalTauntTraceEnabled(Player*) { return false; } }
class CastSpellAction
{
protected:
    PlayerbotAI* botAI;
    Player* bot;
    std::string spell;
    bool CanStartAttack(Unit* unit) { return unit->assist; }
public:
    CastSpellAction(PlayerbotAI* ai, std::string name) : botAI(ai), bot(ai->player), spell(name) {}
    virtual std::string const GetTargetName() { return "current target"; }
    virtual bool isUseful() { return botAI->parentUseful; }
};
class CastMeleeSpellAction : public CastSpellAction
{
public:
    using CastSpellAction::CastSpellAction;
    bool isUseful() override { assert(false && "must bypass the shared melee gate"); return false; }
};

class CastConsecrationAction : public CastMeleeSpellAction
{
public:
    CastConsecrationAction(PlayerbotAI* botAI) : CastMeleeSpellAction(botAI, "consecration") {}
    std::string const GetTargetName() override { return "self target"; }
    bool isUseful() override;
};
bool CastConsecrationAction::isUseful()
{
    if (!CastSpellAction::isUseful())
        return false;

    SpellInfo const* spellInfo = sSpellMgr->GetSpellInfo(AI_VALUE2(uint32, "spell id", spell));
    if (!spellInfo)
        return false;
    float const radius = spellInfo->Effects[EFFECT_0].CalcRadius(bot);
    if (radius <= 0.0f)
        return false;

    Unit* currentTarget = AI_VALUE(Unit*, "current target");
    auto const canHit = [this, radius, currentTarget](Unit* enemy)
    {
        return enemy && enemy->IsAlive() && bot->IsInMap(enemy) && bot->InSamePhase(enemy) &&
               (enemy == currentTarget || enemy->IsInCombat()) && bot->GetExactDist(enemy) <= radius &&
               bot->IsValidAttackTarget(enemy) && bot->IsWithinLOSInMap(enemy) && CanStartAttack(enemy);
    };
    auto const finish = [this, radius, currentTarget](Unit const* enemy)
    {
        if (ai::paladin::IsTribunalTauntTraceEnabled(bot))
            LOG_TRACE("playerbots.tribunaltaunt",
                      "tribunal-consecration-range app_ms={} instance={} paladin={} useful={} radius={:.3f} "
                      "enemy={} current={} target_value=\"{}\"",
                      getMSTime(), bot->GetInstanceId(), bot->GetGUID().ToString(), enemy != nullptr, radius,
                      enemy ? enemy->GetGUID().ToString() : "none",
                      currentTarget ? currentTarget->GetGUID().ToString() : "none", GetTargetName());
        return enemy != nullptr;
    };

    if (canHit(currentTarget))
        return finish(currentTarget);
    for (ObjectGuid const& guid : AI_VALUE(GuidVector, "attackers"))
        if (Unit* enemy = botAI->GetUnit(guid); canHit(enemy))
            return finish(enemy);
    return finish(nullptr);
}

int main()
{
    static_assert(std::is_base_of_v<CastMeleeSpellAction, CastConsecrationAction>);
    Player self;
    PlayerbotAI ai{&self};
    CastConsecrationAction action(&ai);
    assert(action.GetTargetName() == "self target");
    int checks = 0;
    auto check = [&](bool expected) { assert(action.isUseful() == expected); ++checks; };
    Unit current, nearby;
    ai.units[1] = &nearby;
    current.distance = 8.830f; nearby.distance = 1.775f;
    ai.current = &current; ai.attackers = {1}; check(true); // archived separate-target case
    ai.attackers.clear(); current.distance = 6.611f; check(true);
    current.distance = 6.654f; check(true);
    current.distance = 8.0f; check(true);
    current.distance = 8.001f; check(false);
    ai.current = nullptr; ai.attackers = {1}; check(true);
    ai.attackers.clear(); check(false);
    ai.attackers = {99}; check(false); // unresolved cached GUID
    ai.attackers = {1}; nearby.combat = false; check(false); // no incidental new pull
    ai.current = &nearby; check(true); // preserve an allowed explicit opener
    nearby.assist = false; check(false); nearby.assist = true;
    nearby.alive = false; check(false); nearby.alive = true;
    nearby.inWorld = false; check(false); nearby.inWorld = true;
    nearby.sameMap = false; check(false); nearby.sameMap = true;
    nearby.samePhase = false; check(false); nearby.samePhase = true;
    nearby.attackable = false; check(false); nearby.attackable = true;
    nearby.visible = false; check(false); nearby.visible = true;
    ai.current = &current; nearby.combat = true;
    ai.parentUseful = false; ai.resolved = 0; check(false); assert(ai.resolved == 0);
    ai.parentUseful = true; ai.spellId = 0; check(false); ai.spellId = 48819;
    info.Effects[0].radius = 0; check(false);
    info.Effects[0].radius = 10; current.distance = 9.5f; check(true); // use actual radius, not melee range
    std::cout << "PASS " << checks << " actual-method policy cases\n";
}
