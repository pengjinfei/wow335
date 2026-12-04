// Harness doubles isolate the actual production policies; navigation and LOS are deterministic inputs.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <functional>
#include <limits>
#include <list>
#include <string>
#include <vector>
#include "G3D/Vector3.h"
#include "G3D/LineSegment.h"

using uint32 = uint32_t;
namespace Movement { using PointsArray = std::vector<G3D::Vector3>; }
class Unit;
class Creature;
class Player;
class PlayerbotAI;
enum class MovementIntent { TACTICAL, POSITIONING, SURVIVAL };
enum MovementGeneratorType { IDLE_MOTION_TYPE, FOLLOW_MOTION_TYPE, POINT_MOTION_TYPE, ESCORT_MOTION_TYPE };
constexpr uint32 UNIT_STATE_CHARGING = 1;
struct LastMovement
{
    MovementIntent intent = MovementIntent::TACTICAL;
    std::string issuer;
};
struct MotionMaster
{
    MovementGeneratorType type = ESCORT_MOTION_TYPE;
    MovementGeneratorType GetCurrentMovementGeneratorType() const { return type; }
};
struct MoveSpline { uint32 id = 7; uint32 GetId() const { return id; } };
constexpr uint32 MAP_HALLS_OF_STONE = 599;
constexpr uint32 NPC_SEARING_GAZE_TRIGGER = 28265;
constexpr uint32 IN_PROGRESS = 1;
constexpr uint32 PATHFIND_NORMAL = 1;
constexpr float INVALID_HEIGHT = -100000.0f;
constexpr int LINEOFSIGHT_ALL_CHECKS = 0;
namespace VMAP { enum class ModelIgnoreFlags { Nothing }; }
// Mirror PathGenerator.h's macro namespace so a local name collision is caught here too.
#define MAX_PATH_LENGTH 512
#define LOG_TRACE(...) ((void)0)
constexpr int PERF_MON_ACTION = 0;
struct PerfMonitorScope { explicit PerfMonitorScope(void*) {} };
struct PerfMonitor { void* acquire(int, char const*) { return nullptr; } } sPerfMonitor;

struct Map
{
    bool heroic = true;
    bool collision = true;
    bool collisionClipped = false;
    bool normalPath = true;
    float height = 0;
    uint32 navigationCalls = 0;
    std::function<Movement::PointsArray(Player*, float, float, float)> route;
    std::function<bool(float, float, float, float, float, float)> sight =
        [](float, float, float, float, float, float) { return true; };
    bool IsHeroic() const { return heroic; }
    float GetHeight(uint32, float, float, float, bool, float) const { return height; }
    bool CheckCollisionAndGetValidCoords(Player*, float, float, float, float& x, float&, float&) const
    {
        if (collisionClipped) x += 1;
        return collision;
    }
    bool isInLineOfSight(float x, float y, float z, float tx, float ty, float tz, uint32, int,
                         VMAP::ModelIgnoreFlags) const { return sight(x, y, z, tx, ty, tz); }
};
struct InstanceScript
{
    uint32 state = IN_PROGRESS;
    uint32 GetBossState(uint32 index) const { assert(index == 2); return state; }
};
class Unit
{
public:
    G3D::Vector3 pos{0, 0, 0};
    Map* map = nullptr;
    bool alive = true, combat = true, world = true, player = false;
    uint32 phase = 1, instanceId = 1, entry = 0;
    float collisionHeight = 2;
    float GetPositionX() const { return pos.x; }
    float GetPositionY() const { return pos.y; }
    float GetPositionZ() const { return pos.z; }
    float GetExactDist2d(float x, float y) const { return std::hypot(pos.x - x, pos.y - y); }
    float GetExactDist2d(Unit const* other) const { return GetExactDist2d(other->pos.x, other->pos.y); }
    float GetExactDist(float x, float y, float z) const { return (pos - G3D::Vector3(x, y, z)).length(); }
    bool IsAlive() const { return alive; }
    bool IsInCombat() const { return combat; }
    bool IsInWorld() const { return world; }
    bool IsPlayer() const { return player; }
    uint32 GetEntry() const { return entry; }
    uint32 GetPhaseMask() const { return phase; }
    float GetCollisionHeight() const { return collisionHeight; }
    bool IsInMap(Unit const* other) const
    { return world && other->world && map == other->map && instanceId == other->instanceId; }
    bool InSamePhase(Unit const* other) const { return phase == other->phase; }
    Map* GetMap() const { return map; }
};
class Creature : public Unit {};
class Player : public Unit
{
public:
    bool healer = true;
    uint32 mapId = MAP_HALLS_OF_STONE;
    InstanceScript* instance = nullptr;
    std::list<Creature*> creatures;
    MotionMaster motion;
    MoveSpline spline;
    MoveSpline* movespline = &spline;
    bool charging = false, vehicle = false;
    Player() { player = true; }
    uint32 GetMapId() const { return mapId; }
    InstanceScript* GetInstanceScript() const { return instance; }
    MotionMaster* GetMotionMaster() { return &motion; }
    bool HasUnitState(uint32) const { return charging; }
    void* GetVehicle() const { return vehicle ? const_cast<Player*>(this) : nullptr; }
    void GetCreatureListWithEntryInGrid(std::list<Creature*>& result, uint32 wanted, float range)
    {
        for (Creature* c : creatures)
            if (c->entry == wanted && GetExactDist2d(c) <= range) result.push_back(c);
    }
};
template <typename T> struct TestValue { T value; T Get() { return value; } };
struct Context
{
    TestValue<Unit*> tank{nullptr};
    template <typename T> TestValue<T>* GetValue(char const*) { return &tank; }
};
class PlayerbotAI
{
public:
    Player* bot = nullptr;
    Context context;
    float range = 40;
    Player* GetBot() { return bot; }
    Context* GetAiObjectContext() { return &context; }
    float GetRange(char const*) { return range; }
    static bool IsHeal(Player* player) { return player->healer; }
};
struct PathGenerator
{
    Player* bot;
    Movement::PointsArray points;
    explicit PathGenerator(Player* player) : bot(player) {}
    bool CalculatePath(float x, float y, float z)
    {
        ++bot->map->navigationCalls;
        points = bot->map->route ? bot->map->route(bot, x, y, z)
                                : Movement::PointsArray{bot->pos, {x, y, z}};
        return !points.empty();
    }
    uint32 GetPathType() const { return bot->map->normalPath ? PATHFIND_NORMAL : 0; }
    Movement::PointsArray const& GetPath() const { return points; }
};

// INJECT_PRODUCTION

int main()
{
    Map map;
    InstanceScript instance;
    Player bot, tank, other;
    for (Player* player : {&bot, &tank, &other}) { player->map = &map; player->instance = &instance; }
    PlayerbotAI ai;
    ai.bot = &bot;
    ai.context.tank.value = &tank;
    Creature source;
    source.map = &map;
    source.entry = HoSTribunal::NPC_CUSTODIAN;
    bot.creatures = {&source};
    std::list<Creature*> sources{&source};
    auto finite = [](float value) { return std::isfinite(value); };

    // A1/A2: exact exposure threshold, no dependence on selected target, invalid source filters.
    bot.pos.x = 12;
    assert(HoSTribunal::CalculateHealerSmashExposure(&ai));
    bot.pos.x = 12.01f;
    assert(!HoSTribunal::CalculateHealerSmashExposure(&ai));
    bot.pos.x = 3;
    source.alive = false;
    assert(!HoSTribunal::CalculateHealerSmashExposure(&ai));
    source.alive = true;
    source.combat = false;
    assert(!HoSTribunal::CalculateHealerSmashExposure(&ai));
    source.combat = true;
    source.phase = 2;
    assert(!HoSTribunal::CalculateHealerSmashExposure(&ai));
    source.phase = 1;
    source.instanceId = 2;
    assert(!HoSTribunal::CalculateHealerSmashExposure(&ai));
    source.instanceId = 1;
    assert(finite(TribunalSmashEscapePathLength({{3,0,0},{14,0,0}}, sources, 0)));
    assert(!finite(TribunalSmashEscapePathLength({{3,0,0},{13.99f,0,0}}, sources, 0)));
    // INJECT_HISTORICAL_ENDPOINTS

    // A3: path crossing, progressive smash clearance, preserved initial gaze clearance and no tolerance creep.
    assert(!finite(TribunalSmashEscapePathLength({{-15,0,0},{15,0,0}}, sources, 0)));
    assert(!finite(TribunalSmashEscapePathLength({{3,0,0},{5,0,0},{3.5f,0,0},{14,0,0}}, sources, 0)));
    assert(finite(TribunalGazeEscapePathLength({{3,0,0},{5,0,0},{3.5f,0,0},{6,0,0}}, sources, 0)));
    assert(!finite(TribunalSmashEscapePathLength({{5,0,0},{4.94f,0,0},{4.88f,0,0},{14,0,0}}, sources, 0)));
    Creature second = source;
    second.pos = {8,0,0};
    assert(finite(TribunalSmashEscapePathLength({{0,0,0},{-14,0,0}}, {&source,&second}, 0)));
    second.pos = {-20,0,0};
    assert(!finite(TribunalSmashEscapePathLength({{0,0,0},{-14,0,0}}, {&source,&second}, 0)));
    assert(finite(TribunalGazeEscapePathLength({{0,0,0},{12,0,0}}, {&source,&second}, 0)));

    // A4: both heal targets, current phase, 38yd center range, finite range, and separate collision heights.
    assert(TribunalHealingPointRejection(&ai, {38,0,0}, nullptr) == nullptr);
    assert(std::string(TribunalHealingPointRejection(&ai, {38.1f,0,0}, nullptr)) == "heal_range");
    other.pos = {80,0,0};
    assert(std::string(TribunalHealingPointRejection(&ai, {0,0,0}, &other)) == "heal_range");
    ai.context.tank.value = nullptr;
    assert(std::string(TribunalHealingPointRejection(&ai, {0,0,0}, nullptr)) == "no_heal_anchor");
    ai.context.tank.value = &tank;
    tank.phase = 2;
    assert(std::string(TribunalHealingPointRejection(&ai, {0,0,0}, nullptr)) == "no_heal_anchor");
    tank.phase = 1;
    ai.range = std::numeric_limits<float>::quiet_NaN();
    assert(std::string(TribunalHealingPointRejection(&ai, {0,0,0}, nullptr)) == "no_heal_anchor");
    ai.range = 2;
    assert(TribunalHealingPointRejection(&ai, {0,0,0}, nullptr));
    ai.range = 40;
    bot.collisionHeight = 1.5f;
    tank.collisionHeight = 2.5f;
    tank.pos.z = 10;
    map.sight = [](float, float, float z, float, float, float tz) { return z == 9.5f && tz == 12.5f; };
    assert(TribunalHealingPointRejection(&ai, {0,0,8}, nullptr) == nullptr);
    assert(std::string(TribunalHealingPointRejection(&ai, {0,0,0}, nullptr)) == "heal_los");
    map.sight = [](float,float,float,float,float,float) { return true; };
    tank.pos = {0,0,0};

    // A5: empty path, non-finite point, wrong floor, excessive path length and start displacement.
    assert(!finite(TribunalSmashEscapePathLength({}, sources, 0)));
    assert(!finite(TribunalSmashEscapePathLength({{0,0,0},{14,0,5}}, sources, 0)));
    assert(!finite(TribunalSmashEscapePathLength({{0,0,0},{31,0,0}}, sources, 0)));
    assert(!finite(TribunalSmashEscapePathLength({{0,0,0},{std::numeric_limits<float>::infinity(),0,0}}, sources, 0)));
    float length = 0;
    bot.pos = {0,0,0};
    assert(std::string(TribunalHealerPathRejection(&ai, {{2,0,0},{14,0,0}}, sources, {}, nullptr, nullptr, length)) == "path_start");

    // A6: unchanged production yield verdict; POINT/POSITIONING still yields after a speed relaunch.
    LastMovement last;
    last.intent = MovementIntent::POSITIONING;
    assert(!JudgeMovementForCast(&bot, last).canYield);
    bot.motion.type = POINT_MOTION_TYPE;
    assert(JudgeMovementForCast(&bot, last).canYield);
    bot.spline.id = 8;
    assert(JudgeMovementForCast(&bot, last).canYield);
    last.intent = MovementIntent::TACTICAL;
    assert(!JudgeMovementForCast(&bot, last).canYield);
    last.intent = MovementIntent::POSITIONING;
    bot.charging = true;
    assert(!JudgeMovementForCast(&bot, last).canYield);
    bot.charging = false;
    bot.vehicle = true;
    assert(!JudgeMovementForCast(&bot, last).canYield);
    bot.vehicle = false;
    bot.motion.type = POINT_MOTION_TYPE;
    assert(JudgeMovementForCast(&bot, last).canYield);
    last.intent = MovementIntent::TACTICAL;
    assert(!JudgeMovementForCast(&bot, last).canYield);
    bot.motion.type = FOLLOW_MOTION_TYPE;
    assert(JudgeMovementForCast(&bot, last).canYield);
    bot.motion.type = ESCORT_MOTION_TYPE;

    // R7: prefer intersection, then smash-only, then preserve an already gaze-safe fallback.
    assert(TribunalHealerGazeTier(&ai, {{0,0,0},{15,0,0}}, sources, 0) == 0);
    map.sight = [](float,float,float,float,float,float) { return false; };
    assert(TribunalHealerGazeTier(&ai, {{0,0,0},{15,0,0}}, sources, 0) == 1);
    assert(TribunalHealerGazeTier(&ai, {{0,0,0},{12,0,0}}, sources, 0) == 2);
    map.sight = [](float,float,float,float,float,float) { return true; };

    // A7: scope is the live heroic Tribunal healer, not just map membership.
    assert(HoSTribunal::IsHealerActive(&ai));
    map.heroic = false;
    assert(!HoSTribunal::IsHealerActive(&ai));
    map.heroic = true;
    instance.state = 0;
    assert(!HoSTribunal::IsHealerActive(&ai));
    instance.state = IN_PROGRESS;
    bot.healer = false;
    assert(!HoSTribunal::IsHealerActive(&ai));
    bot.healer = true;
    bot.mapId = 600;
    assert(!HoSTribunal::IsHealerActive(&ai));
    bot.mapId = MAP_HALLS_OF_STONE;

    // A8: real selector with controlled navigation, no-risk/no-anchor short circuit, collision and call cap.
    auto accept = [](G3D::Vector3 const&) -> char const* { return nullptr; };
    Movement::PointsArray points;
    bot.creatures.clear();
    assert(std::string(FindTribunalHealerPath(&ai, nullptr, nullptr, points, length, false, accept)) == "no_hazard");
    assert(map.navigationCalls == 0);
    bot.creatures = {&source};
    ai.context.tank.value = nullptr;
    assert(std::string(FindTribunalHealerPath(&ai, nullptr, nullptr, points, length, false, accept)) == "no_heal_anchor");
    assert(map.navigationCalls == 0);
    ai.context.tank.value = &tank;
    map.normalPath = false;
    assert(std::string(FindTribunalHealerPath(&ai, nullptr, nullptr, points, length, false, accept)) == "no_safe_intersection");
    assert(map.navigationCalls == 48 && points.empty());
    map.normalPath = true;
    map.navigationCalls = 0;
    map.route = [](Player* p, float, float, float) { return Movement::PointsArray{p->pos, {15,0,0}}; };
    assert(FindTribunalHealerPath(&ai, nullptr, nullptr, points, length, false, accept) == nullptr);
    assert(map.navigationCalls == 16 && points.back().x == 15 && length == 15);
    points.clear();
    map.navigationCalls = 0;
    map.collisionClipped = true;
    assert(std::string(FindTribunalHealerPath(&ai, nullptr, nullptr, points, length, false, accept)) == "no_safe_intersection");
    assert(map.navigationCalls == 48 && points.empty());
    map.collisionClipped = false;
    map.route = [](Player* p, float, float, float)
    {
        return p->map->navigationCalls == 1 ? Movement::PointsArray{p->pos, {0,5,0}, {14,0,0}}
                                            : Movement::PointsArray{p->pos, {15,0,0}};
    };
    map.navigationCalls = 0;
    assert(FindTribunalHealerPath(&ai, nullptr, nullptr, points, length, false, accept) == nullptr);
    assert(points.back().x == 15 && length == 15 && map.navigationCalls == 16);
}
