// The actual action declaration and methods are injected by check.py; core services are doubles.
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

using uint32 = std::uint32_t;
constexpr uint32 NPC_TRIBUNAL_PROTECTOR = 27983;
constexpr uint32 SPELL_HAND_OF_RECKONING = 62124;
struct Unit
{
    Unit* victim = nullptr;
    Unit* GetVictim() const { return victim; }
    uint32 GetEntry() const { return NPC_TRIBUNAL_PROTECTOR; }
};
struct Player : Unit {};
struct PlayerbotAI
{
    Player* player;
    Unit* target = nullptr;
    bool useful = true;
    bool possible = true;
    int targetReads = 0;
    int usefulCalls = 0;
    int possibleCalls = 0;
};
class CastSpellAction
{
protected:
    PlayerbotAI* botAI;
    Player* bot;
public:
    CastSpellAction(PlayerbotAI* ai, std::string) : botAI(ai), bot(ai->player) {}
    virtual ~CastSpellAction() = default;
    Unit* GetTarget() { ++botAI->targetReads; return botAI->target; }
    virtual bool isUseful() { ++botAI->usefulCalls; return botAI->useful; }
    virtual bool isPossible() { ++botAI->possibleCalls; return botAI->possible; }
};
namespace ai::paladin
{
bool traceEnabled = false;
int traces = 0;
bool lastPossible = false;
bool IsTribunalTauntTraceEnabled(Player*) { return traceEnabled; }
void TraceTribunalTauntCast(Player*, Unit*, uint32, bool possible, uint32)
{
    ++traces;
    lastPossible = possible;
}
}
uint32 getMSTime() { return 0; }

class CastHandOfReckoningAction : public CastSpellAction
{
public:
    CastHandOfReckoningAction(PlayerbotAI* botAI) : CastSpellAction(botAI, "hand of reckoning") {}
    bool isUseful() override;
    bool isPossible() override;
};
bool CastHandOfReckoningAction::isUseful()
{
    Unit* target = GetTarget();
    return target && target->GetVictim() != bot && CastSpellAction::isUseful();
}
bool CastHandOfReckoningAction::isPossible()
{
    bool const possible = CastSpellAction::isPossible();
    if (ai::paladin::IsTribunalTauntTraceEnabled(bot))
        if (Unit* target = GetTarget(); target && target->GetEntry() == NPC_TRIBUNAL_PROTECTOR)
            ai::paladin::TraceTribunalTauntCast(bot, target, SPELL_HAND_OF_RECKONING, possible, getMSTime());

    return possible;
}

int main()
{
    int cases = 0;
    auto check = [&](char const* name, bool condition)
    {
        if (!condition)
            throw std::runtime_error(name);
        ++cases;
    };
    try
    {
        Player tank, teammate, otherTank;
        Unit guard, nextGuard;
        PlayerbotAI ai{&tank};
        CastHandOfReckoningAction action(&ai);

        ai.target = &guard;
        guard.victim = &tank;
        check("already held skips parent", !action.isUseful() && ai.usefulCalls == 0);
        ai.target = nullptr;
        check("null target skips parent", !action.isUseful() && ai.usefulCalls == 0);
        ai.target = &guard;
        guard.victim = &teammate;
        check("teammate victim delegates", action.isUseful() && ai.usefulCalls == 1);
        guard.victim = &otherTank;
        check("another tank keeps existing parent decision", action.isUseful() && ai.usefulCalls == 2);
        guard.victim = nullptr;
        check("unengaged pull target delegates", action.isUseful() && ai.usefulCalls == 3);

        guard.victim = &teammate;
        ai.useful = false;
        check("parent rejection remains effective", !action.isUseful() && ai.usefulCalls == 4);
        ai.useful = true;
        guard.victim = &tank;
        check("recheck held after prerequisite", !action.isUseful() && ai.usefulCalls == 4);
        guard.victim = &teammate;
        check("recheck newly lost target", action.isUseful() && ai.usefulCalls == 5);

        guard.victim = &tank;
        nextGuard.victim = &teammate;
        ai.target = &nextGuard;
        check("reads replacement current target", action.isUseful() && ai.usefulCalls == 6);
        ai.target = &guard;
        CastSpellAction* base = &action;
        check("virtual dispatch uses new guard", !base->isUseful() && ai.usefulCalls == 6);

        guard.victim = &teammate;
        ai.possible = false;
        check("existing possible rejection preserved", action.isUseful() && !action.isPossible() &&
              ai.possibleCalls == 1);
        ai.possible = true;
        ai::paladin::traceEnabled = true;
        check("existing possible trace preserved", action.isPossible() && ai::paladin::traces == 1 &&
              ai::paladin::lastPossible);
        ai.possible = false;
        check("existing impossible trace preserved", !action.isPossible() && ai::paladin::traces == 2 &&
              !ai::paladin::lastPossible);
        check("fresh target read on each usefulness check", ai.targetReads == 13);
    }
    catch (std::exception const& error)
    {
        std::cerr << "FAIL after " << cases << " cases: " << error.what() << '\n';
        return 1;
    }
    std::cout << "PASS: " << cases << " actual-method boundary cases\n";
}
