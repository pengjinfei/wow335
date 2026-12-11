from pathlib import Path
p = Path.home() / "IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/PoS/PoSActions.cpp"
s = p.read_text()
def sub(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
block = """constexpr float WARRIOR_SPAWN_X = 1061.0f, WARRIOR_SPAWN_Y = 103.0f;  // where the general summons them
constexpr float WARRIOR_LANE_X = 1052.0f, WARRIOR_LANE_Y = 123.0f;    // where the Warriors meet the slaves
constexpr float WARRIOR_KEEP_AWAY = 24.0f;  // the Warriors took players 13-21 yd from their walk

// Distance from (x, y) to the Fallen Warriors' whole walk, spawn to lane.
float WarriorWalkDistance(float x, float y)
{
    float const wx = WARRIOR_LANE_X - WARRIOR_SPAWN_X, wy = WARRIOR_LANE_Y - WARRIOR_SPAWN_Y;
    float const t = std::clamp(((x - WARRIOR_SPAWN_X) * wx + (y - WARRIOR_SPAWN_Y) * wy) / (wx * wx + wy * wy), 0.0f, 1.0f);
    return std::hypot(x - (WARRIOR_SPAWN_X + t * wx), y - (WARRIOR_SPAWN_Y + t * wy));
}
"""
sub("namespace\n{\n" + block + "}\n\nbool TyrannusAction::KeepOutOfSlaveFight()", "bool TyrannusAction::KeepOutOfSlaveFight()")
sub("namespace\n{\n// The hazard escapes below move at MOVEMENT_FORCED", "namespace\n{\n" + block + "\n// The hazard escapes below move at MOVEMENT_FORCED")
sub("""// beyond it), out to `maxStep` yd. False when there is none.
bool NearestClearSpot(Player* bot, std::vector<Position> const& hazards, float clear, Unit* center, float reach,
                      float maxStep, float& tx, float& ty)
{
    float const bx = bot->GetPositionX(), by = bot->GetPositionY(), bz = bot->GetPositionZ();""",
"""// beyond it), out to `maxStep` yd. False when there is none. With `avoidWarriors` no spot nearer the Fallen Warriors' walk
// than the bot already is, inside WARRIOR_KEEP_AWAY: escaping Icy Blast toward it, the priest went 33 -> 19 yd from the
// walk and three Warriors killed it (pos_reach2 r4).
bool NearestClearSpot(Player* bot, std::vector<Position> const& hazards, float clear, Unit* center, float reach,
                      float maxStep, float& tx, float& ty, bool avoidWarriors = false)
{
    float const bx = bot->GetPositionX(), by = bot->GetPositionY(), bz = bot->GetPositionZ();
    float const walkNow = WarriorWalkDistance(bx, by);""")
sub("""                            [&](Position const& h) { return h.GetExactDist2d(x, y) < clear; }))
                continue;
            float cost = step;""", """                            [&](Position const& h) { return h.GetExactDist2d(x, y) < clear; }))
                continue;
            if (avoidWarriors)
                if (float const walk = WarriorWalkDistance(x, y); walk < WARRIOR_KEEP_AWAY && walk < walkNow)
                    continue;
            float cost = step;""")
sub("if (!NearestClearSpot(bot, patches, ICY_BLAST_CLEAR + 0.5f, center, ReachFor(botAI, bot), 18.0f, tx, ty))",
    "if (!NearestClearSpot(bot, patches, ICY_BLAST_CLEAR + 0.5f, center, ReachFor(botAI, bot), 18.0f, tx, ty, true))")
p.write_text(s); print("ok")
