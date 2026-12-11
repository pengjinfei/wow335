from pathlib import Path
p = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Base/Actions/ReachTargetActions.cpp"
s = p.read_text()
a = """    float const reach = bot->GetCombatReach() + target->GetCombatReach();
    float const closeTo = bot->GetExactDist(target) > 10.0f + reach ? 8.0f : 2.0f;
    return ReachCombatTo(target, closeTo);
"""
b = """    float const reach = bot->GetCombatReach() + target->GetCombatReach();
    if (bot->GetExactDist(target) > 10.0f + reach)
        return ReachCombatTo(target, 8.0f);
    // Close and still out of sight: walk onto the target itself. ReachCombatTo stops 2 yd + both reaches short, which from
    // 5.6 yd was a 0.6 yd step still behind what was in the way; the priest stood 5-9 yd from the tank 20 s, the tank at
    // 6%, and it died (Pit of Saron first ambush by the Forge, pos_hold1441 realm 5). Sight back, the trigger goes out.
    return MoveTo(target->GetMapId(), target->GetPositionX(), target->GetPositionY(), target->GetPositionZ(), false, false,
                  false, false, MovementPriority::MOVEMENT_COMBAT);
"""
assert s.count(a) == 1
p.write_text(s.replace(a, b)); print("ok")
