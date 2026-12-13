root = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/"
def edit(name, old, new):
    p = root + name; s = open(p).read()
    assert s.count(old) == 1, (name, old[:60])
    open(p, "w").write(s.replace(old, new))

edit("FoSTriggers.h", "    NPC_CORRUPTED_SOUL_FRAGMENT = 36535,", "    NPC_CORRUPTED_SOUL_FRAGMENT = 36535,\n    NPC_SOULGUARD_REAPER = 36499,")
edit("FoSTriggers.h", """class DevourerOfSoulsTrigger : public Trigger
{""", """// Soulguard Reaper's Frost Nova (heroic 70209): instant, damage to everyone within 15 yd of him.
float constexpr REAPER_NOVA_RADIUS = 15.0f;
bool ReaperNovaReaches(Player* bot, float x, float y, float margin);

class ReaperFrostNovaTrigger : public Trigger
{
public:
    ReaperFrostNovaTrigger(PlayerbotAI* botAI) : Trigger(botAI, "reaper frost nova") {}
    bool IsActive() override;
};

class DevourerOfSoulsTrigger : public Trigger
{""")

edit("FoSTriggers.cpp", "bool BronjahmFearWardTrigger::IsActive()", """bool ReaperNovaReaches(Player* bot, float x, float y, float margin)
{
    std::list<Creature*> reapers;
    bot->GetCreatureListWithEntryInGrid(reapers, NPC_SOULGUARD_REAPER, REAPER_NOVA_RADIUS + 20.0f);
    for (Creature* reaper : reapers)
        if (reaper->IsAlive() && reaper->IsInCombat() && reaper->GetExactDist2d(x, y) < REAPER_NOVA_RADIUS + margin)
            return true;
    return false;
}

bool ReaperFrostNovaTrigger::IsActive()
{
    // Healer and ranged stand out of it, as players do; inside it they took 16 novas a run at pack 180, the healer
    // 3.5 of them, mostly 5-10 yd from the reaper (2026-12-13 fos_k3..fos_k5), and two of the three deaths there
    // were a healer and a mage in it. Melee cannot.
    if (!bot->IsInCombat() || botAI->IsTank(bot) || (!botAI->IsRanged(bot) && !botAI->IsHeal(bot)))
        return false;
    return ReaperNovaReaches(bot, bot->GetPositionX(), bot->GetPositionY(), 1.5f);
}

bool BronjahmFearWardTrigger::IsActive()""")

edit("FoSTriggerContext.h", """        creators["bronjahm fear ward"] = &WotlkDungeonFoSTriggerContext::bronjahm_fear_ward;""",
"""        creators["bronjahm fear ward"] = &WotlkDungeonFoSTriggerContext::bronjahm_fear_ward;
        creators["reaper frost nova"] = &WotlkDungeonFoSTriggerContext::reaper_frost_nova;""")
edit("FoSTriggerContext.h", """    static Trigger* bronjahm_fear_ward(PlayerbotAI* botAI) { return new BronjahmFearWardTrigger(botAI); }""",
"""    static Trigger* bronjahm_fear_ward(PlayerbotAI* botAI) { return new BronjahmFearWardTrigger(botAI); }
    static Trigger* reaper_frost_nova(PlayerbotAI* botAI) { return new ReaperFrostNovaTrigger(botAI); }""")

edit("FoSActions.h", """class AttackCorruptedSoulFragmentAction : public AttackAction""",
"""class MoveFromReaperNovaAction : public MovementAction
{
public:
    MoveFromReaperNovaAction(PlayerbotAI* botAI) : MovementAction(botAI, "move from reaper nova") {}
    bool Execute(Event event) override;
};

class AttackCorruptedSoulFragmentAction : public AttackAction""")

edit("FoSActions.cpp", "bool MoveFromBronjahmAction::Execute(Event /*event*/)", """bool MoveFromReaperNovaAction::Execute(Event /*event*/)
{
    Creature* reaper = bot->FindNearestCreature(NPC_SOULGUARD_REAPER, REAPER_NOVA_RADIUS + 2.0f);
    if (!reaper)
        return false;

    // Straight out from him, turning up to 60 degrees either way for a spot clear of every reaper and in sight:
    // a short step back the way the bot is already standing, not a run across the room into the next pack.
    float const away = reaper->GetAngle(bot);
    float const out = REAPER_NOVA_RADIUS + 3.0f;
    for (float turn : {0.0f, 0.524f, -0.524f, 1.047f, -1.047f})
    {
        float const x = reaper->GetPositionX() + out * std::cos(away + turn);
        float const y = reaper->GetPositionY() + out * std::sin(away + turn);
        if (ReaperNovaReaches(bot, x, y, 2.5f) || !bot->IsWithinLOS(x, y, bot->GetPositionZ()))
            continue;
        return MoveTo(bot->GetMapId(), x, y, bot->GetPositionZ(), false, false, false, false,
                      MovementPriority::MOVEMENT_FORCED);
    }
    return false;
}

bool MoveFromBronjahmAction::Execute(Event /*event*/)""")

edit("FoSActionContext.h", """        creators["bronjahm fear ward"] = &WotlkDungeonFoSActionContext::bronjahm_fear_ward;""",
"""        creators["bronjahm fear ward"] = &WotlkDungeonFoSActionContext::bronjahm_fear_ward;
        creators["move from reaper nova"] = &WotlkDungeonFoSActionContext::move_from_reaper_nova;""")
edit("FoSActionContext.h", """    static Action* bronjahm_fear_ward(PlayerbotAI* botAI) { return new BronjahmFearWardAction(botAI); }""",
"""    static Action* bronjahm_fear_ward(PlayerbotAI* botAI) { return new BronjahmFearWardAction(botAI); }
    static Action* move_from_reaper_nova(PlayerbotAI* botAI) { return new MoveFromReaperNovaAction(botAI); }""")

edit("FoSStrategy.cpp", """    triggers.push_back(new TriggerNode("bronjahm fear ward",""",
"""    triggers.push_back(new TriggerNode("reaper frost nova",
        { NextAction("move from reaper nova", ACTION_MOVE + 4) }));
    triggers.push_back(new TriggerNode("bronjahm fear ward",""")
print("ok")
