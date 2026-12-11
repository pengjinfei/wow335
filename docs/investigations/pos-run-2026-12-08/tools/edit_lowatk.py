from pathlib import Path
src = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src"
def sub(p, a, b):
    s = p.read_text(); assert s.count(a) == 1, (p.name, a[:60]); p.write_text(s.replace(a, b))
sub(src / "Ai/Base/Trigger/HealthTriggers.h", """class CriticalHealthTrigger : public LowHealthTrigger
{""", """// Low health with something attacking the bot itself. On heroics two hits of 9-10k take a 17-18k caster or rogue from
// 46% to dead, so the "critical health" (25%) saves never came: a Wrathbone Coldwraith's second Frostbolt killed the
// rogue, Cloak of Shadows ready (Pit of Saron, pos_p1352 r8); Fallen Warriors killed the mage, Ice Block ready
// (pos_open2 r8, pos_hold1441 r7).
class LowHealthAttackedTrigger : public LowHealthTrigger
{
public:
    LowHealthAttackedTrigger(PlayerbotAI* botAI) : LowHealthTrigger(botAI, "low health attacked") {}

    bool IsActive() override { return LowHealthTrigger::IsActive() && !bot->getAttackers().empty(); }
};

class CriticalHealthTrigger : public LowHealthTrigger
{""")
sub(src / "Ai/Base/TriggerContext.h", """        creators["low health"] = &TriggerContext::LowHealth;
""", """        creators["low health"] = &TriggerContext::LowHealth;
        creators["low health attacked"] = &TriggerContext::LowHealthAttacked;
""")
sub(src / "Ai/Base/TriggerContext.h", """    static Trigger* LowHealth(PlayerbotAI* botAI) { return new LowHealthTrigger(botAI); }
""", """    static Trigger* LowHealth(PlayerbotAI* botAI) { return new LowHealthTrigger(botAI); }
    static Trigger* LowHealthAttacked(PlayerbotAI* botAI) { return new LowHealthAttackedTrigger(botAI); }
""")
sub(src / "Ai/Class/Mage/Strategy/GenericMageStrategy.cpp", """    triggers.push_back(new TriggerNode("critical health", { NextAction("ice block", 90.0f) }));
""", """    triggers.push_back(new TriggerNode("critical health", { NextAction("ice block", 90.0f) }));
    triggers.push_back(new TriggerNode("low health attacked", { NextAction("ice block", 88.0f) }));
""")
sub(src / "Ai/Class/Rogue/Strategy/GenericRogueStrategy.cpp", """    triggers.push_back(
        new TriggerNode(
            "critical health",
            {
                NextAction("cloak of shadows", ACTION_HIGH + 7)
            }
        )
    );
""", """    triggers.push_back(
        new TriggerNode(
            "critical health",
            {
                NextAction("cloak of shadows", ACTION_HIGH + 7)
            }
        )
    );

    triggers.push_back(
        new TriggerNode(
            "low health attacked",
            {
                NextAction("cloak of shadows", ACTION_HIGH + 10)
            }
        )
    );
""")
print("ok")
