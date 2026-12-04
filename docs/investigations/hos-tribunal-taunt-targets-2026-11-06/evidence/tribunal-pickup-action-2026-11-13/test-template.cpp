// Production declarations/methods are injected; map, group and spell services are doubles.
#include <cstdint>
#include <functional>
#include <iostream>
#include <stdexcept>
#include <string>

using uint32 = std::uint32_t;
constexpr uint32 MAP_HALLS_OF_STONE = 599, CLASS_PALADIN = 2, UNIT_STATE_LOST_CONTROL = 1;
constexpr uint32 IN_PROGRESS = 1, NPC_TRIBUNAL_PROTECTOR = 27983, SPELL_HAND_OF_RECKONING = 62124;
struct Event {};
struct Map { bool heroic = true; bool IsHeroic() const { return heroic; } };
struct InstanceScript
{
    uint32 state = IN_PROGRESS;
    uint32 GetBossState(uint32 index) const { return index == 2 ? state : 0; }
};
struct Group { bool member = true; bool IsMember(uint32) const { return member; } };
struct Player;
struct Unit
{
    virtual ~Unit() = default;
    bool alive = true, world = true, valid = true, melee = true;
    uint32 entry = 27983, map = 599, instanceId = 1, phase = 1;
    Unit* victim = nullptr;
    virtual Player* ToPlayer() { return nullptr; }
    bool IsAlive() const { return alive; }
    bool IsInWorld() const { return world; }
    uint32 GetEntry() const { return entry; }
    Unit* GetVictim() const { return victim; }
};
struct Player : Unit
{
    bool tank = false, combat = true, impaired = false;
    uint32 cls = CLASS_PALADIN;
    Map* mapObject = nullptr;
    InstanceScript* instance = nullptr;
    Group* group = nullptr;
    Player* ToPlayer() override { return this; }
    uint32 GetMapId() const { return map; }
    Map* GetMap() const { return mapObject; }
    InstanceScript const* GetInstanceScript() const { return instance; }
    Group const* GetGroup() const { return group; }
    bool IsInCombat() const { return combat; }
    uint32 getClass() const { return cls; }
    bool HasUnitState(uint32) const { return impaired; }
    bool IsInMap(Unit const* other) const { return map == other->map && instanceId == other->instanceId; }
    bool InSamePhase(Unit const* other) const { return phase == other->phase; }
    bool IsValidAttackTarget(Unit const* other) const { return other->valid; }
    bool IsWithinMeleeRange(Unit const* other) const { return other->melee; }
    uint32 GetGUID() const { return 1; }
};
struct AiObjectContext { Unit* current = nullptr; };
struct PlayerbotAI
{
    Player* player;
    AiObjectContext context{};
    bool castable = true, parentUseful = true;
    int executions = 0;
    Unit* executedTarget = nullptr;
    Player* GetBot() { return player; }
    AiObjectContext* GetAiObjectContext() { return &context; }
    static bool IsTank(Player const* p) { return p->tank; }
    bool CanCastSpell(std::string const& spell, Unit* target)
    {
        return spell == "hand of reckoning" && target && castable;
    }
};
#define AI_VALUE(type, name) context->current
class CastSpellAction
{
protected:
    PlayerbotAI* botAI;
    Player* bot;
    std::string spell;
public:
    CastSpellAction(PlayerbotAI* ai, std::string name) : botAI(ai), bot(ai->player), spell(name) {}
    virtual ~CastSpellAction() = default;
    virtual std::string const getName() { return spell; }
    virtual Unit* GetTarget() { return botAI->context.current; }
    virtual bool isUseful() { return botAI->parentUseful; }
    virtual bool isPossible() { return botAI->CanCastSpell(spell, GetTarget()); }
    virtual bool Execute(Event)
    {
        Unit* target = GetTarget();
        if (!botAI->CanCastSpell(spell, target))
            return false;
        ++botAI->executions;
        botAI->executedTarget = target;
        botAI->castable = false;
        return true;
    }
};
class Trigger
{
protected:
    PlayerbotAI* botAI;
public:
    Trigger(PlayerbotAI* ai, std::string) : botAI(ai) {}
    virtual ~Trigger() = default;
    virtual bool IsActive() { return false; }
};
namespace ai::paladin
{
bool IsTribunalTauntTraceEnabled(Player*) { return false; }
void TraceTribunalTauntCast(Player*, Unit*, uint32, bool, uint32) {}
}
uint32 getMSTime() { return 0; }
namespace HoSTribunal { Unit* FindPickupProtectorTarget(PlayerbotAI*); }

// INJECT_PRODUCTION

struct Fixture
{
    Map map;
    InstanceScript instance;
    Group group;
    Player tank, teammate, otherTank;
    Unit guard, replacement;
    PlayerbotAI ai{&tank};
    Fixture()
    {
        tank.tank = true;
        tank.mapObject = &map;
        tank.instance = &instance;
        tank.group = &group;
        otherTank.tank = true;
        guard.victim = &teammate;
        replacement.victim = &teammate;
        ai.context.current = &guard;
    }
};

int main()
{
    int cases = 0;
    auto check = [&](char const* name, bool condition)
    {
        if (!condition)
            throw std::runtime_error(name);
        ++cases;
    };
    auto rejected = [&](char const* name, std::function<void(Fixture&)> mutate)
    {
        Fixture f;
        mutate(f);
        TribunalPickupProtectorTrigger trigger(&f.ai);
        TribunalPickupProtectorAction action(&f.ai);
        check(name, !trigger.IsActive() && !action.isUseful() && !action.Execute(Event{}) && !f.ai.executions);
    };
    try
    {
        rejected("not HoS", [](Fixture& f) { f.tank.map = 1; });
        rejected("normal difficulty", [](Fixture& f) { f.map.heroic = false; });
        rejected("dead tank", [](Fixture& f) { f.tank.alive = false; });
        rejected("out of combat", [](Fixture& f) { f.tank.combat = false; });
        rejected("wrong class", [](Fixture& f) { f.tank.cls = 1; });
        rejected("not tank", [](Fixture& f) { f.tank.tank = false; });
        rejected("lost control", [](Fixture& f) { f.tank.impaired = true; });
        rejected("missing instance", [](Fixture& f) { f.tank.instance = nullptr; });
        rejected("event ended", [](Fixture& f) { f.instance.state = 0; });
        rejected("no group", [](Fixture& f) { f.tank.group = nullptr; });
        rejected("no target", [](Fixture& f) { f.ai.context.current = nullptr; });
        rejected("wrong entry", [](Fixture& f) { f.guard.entry = 1; });
        rejected("dead guard", [](Fixture& f) { f.guard.alive = false; });
        rejected("removed guard", [](Fixture& f) { f.guard.world = false; });
        rejected("other map", [](Fixture& f) { f.guard.map = 1; });
        rejected("other instance", [](Fixture& f) { f.guard.instanceId = 2; });
        rejected("other phase", [](Fixture& f) { f.guard.phase = 2; });
        rejected("illegal attack", [](Fixture& f) { f.guard.valid = false; });
        rejected("not tank melee", [](Fixture& f) { f.guard.melee = false; });
        rejected("no victim", [](Fixture& f) { f.guard.victim = nullptr; });
        rejected("non-player victim", [](Fixture& f) { f.guard.victim = &f.replacement; });
        rejected("held by self", [](Fixture& f) { f.guard.victim = &f.tank; });
        rejected("other tank", [](Fixture& f) { f.guard.victim = &f.otherTank; });
        rejected("dead victim", [](Fixture& f) { f.teammate.alive = false; });
        rejected("removed victim", [](Fixture& f) { f.teammate.world = false; });
        rejected("outside group", [](Fixture& f) { f.group.member = false; });
        rejected("victim other map", [](Fixture& f) { f.teammate.map = 1; });
        rejected("victim other phase", [](Fixture& f) { f.teammate.phase = 2; });

        Fixture f;
        TribunalPickupProtectorTrigger trigger(&f.ai);
        TribunalPickupProtectorAction action(&f.ai);
        CastHandOfReckoningAction original(&f.ai);
        check("valid proposal", trigger.IsActive() && action.isUseful() && action.isPossible());
        check("distinct queue names", action.getName() != original.getName());
        f.ai.castable = false;
        check("unavailable skill", !trigger.IsActive() && !action.isPossible() && !action.Execute(Event{}));
        f.ai.castable = true;
        f.ai.parentUseful = false;
        check("parent usefulness preserved", !action.isUseful());
        f.ai.parentUseful = true;
        check("initial useful", action.isUseful());
        f.instance.state = 0;
        check("queued event ended", !action.Execute(Event{}) && f.ai.executions == 0);
        f.instance.state = IN_PROGRESS;
        f.ai.context.current = &f.replacement;
        f.replacement.entry = 1;
        check("queued target replaced by trash", !action.Execute(Event{}) && f.ai.executions == 0);
        f.replacement.entry = 27983;
        f.replacement.victim = &f.tank;
        check("queued newly held", !action.isUseful() && !action.Execute(Event{}));
        f.replacement.victim = &f.teammate;
        check("fresh valid replacement", action.Execute(Event{}) && f.ai.executedTarget == &f.replacement);
        check("same spell cooldown service", !original.isPossible() && !trigger.IsActive());
    }
    catch (std::exception const& error)
    {
        std::cerr << "FAIL after " << cases << " cases: " << error.what() << '\n';
        return 1;
    }
    std::cout << "PASS: " << cases << " actual-method boundary cases with core doubles\n";
}
