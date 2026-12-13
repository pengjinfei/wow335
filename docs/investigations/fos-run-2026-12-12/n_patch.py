root = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/"
def edit(name, old, new):
    p = root + name; s = open(p).read()
    assert s.count(old) == 1, (name, old[:60])
    open(p, "w").write(s.replace(old, new))

edit("FoSTriggers.h", """class DevourerOfSoulsTrigger : public Trigger
{""", """class BronjahmFearWardTrigger : public Trigger
{
public:
    BronjahmFearWardTrigger(PlayerbotAI* botAI) : Trigger(botAI, "bronjahm fear ward") {}
    bool IsActive() override;
};

class DevourerOfSoulsTrigger : public Trigger
{""")
edit("FoSTriggers.h", "    SPELL_TREMOR_TOTEM", "    SPELL_FEAR_WARD = 6346,\n    SPELL_TREMOR_TOTEM")

edit("FoSTriggers.cpp", "bool BronjahmTremorTotemTrigger::IsActive()", """bool BronjahmFearWardTrigger::IsActive()
{
    // The healer took 13 of the 38 fears in the 2026-12-13 batches (fos_m..fos_k4), and a healer feared out of the
    // circle can neither heal the group through Magic's Bane nor himself on the slow walk back (fos_k4 realm8).
    // A priest healer wards himself for this phase.
    if (bot->getClass() != CLASS_PRIEST || !botAI->IsHeal(bot) || !bot->HasSpell(SPELL_FEAR_WARD))
        return false;

    return BronjahmStormPhase(FindThreatTarget(bot, "bronjahm")) && !bot->HasAura(SPELL_FEAR_WARD);
}

bool BronjahmTremorTotemTrigger::IsActive()""")

edit("FoSTriggerContext.h", """        creators["bronjahm tremor totem"] = &WotlkDungeonFoSTriggerContext::bronjahm_tremor_totem;""",
"""        creators["bronjahm tremor totem"] = &WotlkDungeonFoSTriggerContext::bronjahm_tremor_totem;
        creators["bronjahm fear ward"] = &WotlkDungeonFoSTriggerContext::bronjahm_fear_ward;""")
edit("FoSTriggerContext.h", """    static Trigger* bronjahm_tremor_totem(PlayerbotAI* botAI) { return new BronjahmTremorTotemTrigger(botAI); }""",
"""    static Trigger* bronjahm_tremor_totem(PlayerbotAI* botAI) { return new BronjahmTremorTotemTrigger(botAI); }
    static Trigger* bronjahm_fear_ward(PlayerbotAI* botAI) { return new BronjahmFearWardTrigger(botAI); }""")

edit("FoSActions.h", """class AttackCorruptedSoulFragmentAction : public AttackAction""",
"""// Fear Ward on himself, not on the main tank (the class buff): named apart from the priest's "fear ward" actions.
class BronjahmFearWardAction : public CastBuffSpellAction
{
public:
    BronjahmFearWardAction(PlayerbotAI* botAI) : CastBuffSpellAction(botAI, "fear ward") {}
    std::string const getName() override { return "bronjahm fear ward"; }
};

class AttackCorruptedSoulFragmentAction : public AttackAction""")
edit("FoSActions.h", """#include "AttackAction.h"
""", """#include "AttackAction.h"
#include "GenericSpellActions.h"
""")

edit("FoSActionContext.h", """        creators["devourer of souls"] = &WotlkDungeonFoSActionContext::devourer_of_souls;""",
"""        creators["devourer of souls"] = &WotlkDungeonFoSActionContext::devourer_of_souls;
        creators["bronjahm fear ward"] = &WotlkDungeonFoSActionContext::bronjahm_fear_ward;""")
edit("FoSActionContext.h", """    static Action* devourer_of_souls(PlayerbotAI* botAI) { return new DevourerOfSoulsAction(botAI); }""",
"""    static Action* devourer_of_souls(PlayerbotAI* botAI) { return new DevourerOfSoulsAction(botAI); }
    static Action* bronjahm_fear_ward(PlayerbotAI* botAI) { return new BronjahmFearWardAction(botAI); }""")

edit("FoSStrategy.cpp", """    triggers.push_back(new TriggerNode("devourer of souls",""",
"""    triggers.push_back(new TriggerNode("bronjahm fear ward",
        { NextAction("bronjahm fear ward", ACTION_HIGH + 5) }));
    triggers.push_back(new TriggerNode("devourer of souls",""")

edit("FoSMultipliers.cpp", """    if (dynamic_cast<TankAssistAction*>(action))""",
"""    // Keep Fear Ward (3 min) for the priest's own storm phase (see BronjahmFearWardTrigger), not on the tank.
    if (dynamic_cast<CastFearWardOnMainTankAction*>(action))
        return 0.0f;

    if (dynamic_cast<TankAssistAction*>(action))""")
edit("FoSMultipliers.cpp", """#include "ShamanActions.h"
""", """#include "PriestActions.h"
#include "ShamanActions.h"
""")
print("ok")
