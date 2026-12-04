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

namespace HoSTribunal
{
constexpr uint32 NPC_CUSTODIAN = 27985;
constexpr float SMASH_EXPOSURE_DISTANCE = 12.0f;
constexpr float SMASH_CLEARANCE = 14.0f;
constexpr float LOCAL_SCAN_RANGE = 45.0f;

bool IsHealerActive(PlayerbotAI* botAI);
bool IsSmashSource(Player const* bot, Creature const* source);
bool CalculateHealerSmashExposure(PlayerbotAI* botAI);
}
constexpr float TRIBUNAL_GAZE_CLEARANCE = 6.0f;
constexpr float TRIBUNAL_GAZE_ESCAPE_DISTANCE = 12.0f;
constexpr float TRIBUNAL_PATH_START_TOLERANCE = 1.0f;
constexpr float TRIBUNAL_COLLISION_TOLERANCE = 0.1f;
bool HoSTribunal::IsHealerActive(PlayerbotAI* botAI)
{
    Player* bot = botAI->GetBot();
    InstanceScript const* instance = bot->GetInstanceScript();
    constexpr uint32 TRIBUNAL_BOSS_INDEX = 2;
    return bot->GetMapId() == MAP_HALLS_OF_STONE && bot->GetMap()->IsHeroic() && bot->IsAlive() && bot->IsInCombat() &&
           PlayerbotAI::IsHeal(bot) && instance && instance->GetBossState(TRIBUNAL_BOSS_INDEX) == IN_PROGRESS;
}
bool HoSTribunal::IsSmashSource(Player const* bot, Creature const* source)
{
    return source && source->GetEntry() == NPC_CUSTODIAN && source->IsAlive() && source->IsInCombat() &&
           bot->IsInMap(source) && bot->InSamePhase(source);
}
bool HoSTribunal::CalculateHealerSmashExposure(PlayerbotAI* botAI)
{
    if (!IsHealerActive(botAI))
        return false;

    Player* bot = botAI->GetBot();
    std::list<Creature*> sources;
    bot->GetCreatureListWithEntryInGrid(sources, NPC_CUSTODIAN, SMASH_EXPOSURE_DISTANCE);
    return std::any_of(
        sources.begin(), sources.end(), [bot](Creature const* source)
        { return IsSmashSource(bot, source) && bot->GetExactDist2d(source) <= SMASH_EXPOSURE_DISTANCE; });
}
float TribunalGazeEscapePathLength(Movement::PointsArray const& points, std::list<Creature*> const& gazes, float startZ)
{
    constexpr float MAX_GAZE_PATH_LENGTH = 30.0f;
    constexpr float FLOOR_TOLERANCE = 4.0f;
    constexpr float DISTANCE_TOLERANCE = 0.1f;
    if (points.size() < 2)
        return std::numeric_limits<float>::infinity();

    float length = 0.0f;
    for (size_t i = 0; i < points.size(); ++i)
    {
        if (std::fabs(points[i].z - startZ) > FLOOR_TOLERANCE)
            return std::numeric_limits<float>::infinity();
        if (i > 0)
            length += (points[i] - points[i - 1]).length();
    }
    if (length > MAX_GAZE_PATH_LENGTH)
        return std::numeric_limits<float>::infinity();

    for (Creature const* gaze : gazes)
    {
        G3D::Vector3 const center(gaze->GetPositionX(), gaze->GetPositionY(), 0.0f);
        if (gaze->GetExactDist2d(points.back().x, points.back().y) < TRIBUNAL_GAZE_CLEARANCE)
            return std::numeric_limits<float>::infinity();
        float clearance = std::min(gaze->GetExactDist2d(points.front().x, points.front().y), TRIBUNAL_GAZE_CLEARANCE);
        for (size_t i = 1; i < points.size(); ++i)
        {
            G3D::Vector3 const from(points[i - 1].x, points[i - 1].y, 0.0f);
            G3D::Vector3 const to(points[i].x, points[i].y, 0.0f);
            auto const segment = G3D::LineSegment::fromTwoPoints(from, to);
            double const distanceSquared =
                from == to ? (center - from).squaredMagnitude() : segment.distanceSquared(center);
            float const minimum = std::max(0.0f, clearance - DISTANCE_TOLERANCE);
            if (distanceSquared < minimum * minimum)
                return std::numeric_limits<float>::infinity();
            if ((to - center).length() >= TRIBUNAL_GAZE_CLEARANCE)
                clearance = TRIBUNAL_GAZE_CLEARANCE;
        }
    }
    return length;
}
bool IsFiniteTribunalPoint(G3D::Vector3 const& point)
{
    return std::isfinite(point.x) && std::isfinite(point.y) && std::isfinite(point.z);
}
float TribunalSmashEscapePathLength(Movement::PointsArray const& points, std::list<Creature*> const& sources,
                                    float startZ)
{
    constexpr float MAX_SMASH_PATH_LENGTH = 30.0f;
    constexpr float FLOOR_TOLERANCE = 4.0f;
    if (points.size() < 2)
        return std::numeric_limits<float>::infinity();

    float length = 0.0f;
    for (size_t i = 0; i < points.size(); ++i)
    {
        if (!IsFiniteTribunalPoint(points[i]) || std::fabs(points[i].z - startZ) > FLOOR_TOLERANCE)
            return std::numeric_limits<float>::infinity();
        if (i > 0)
            length += (points[i] - points[i - 1]).length();
    }
    if (!std::isfinite(length) || length > MAX_SMASH_PATH_LENGTH)
        return std::numeric_limits<float>::infinity();

    for (Creature const* source : sources)
    {
        G3D::Vector3 const center(source->GetPositionX(), source->GetPositionY(), 0.0f);
        if (!IsFiniteTribunalPoint(center) ||
            source->GetExactDist2d(points.back().x, points.back().y) < HoSTribunal::SMASH_CLEARANCE)
            return std::numeric_limits<float>::infinity();

        float clearance =
            std::min(source->GetExactDist2d(points.front().x, points.front().y), HoSTribunal::SMASH_CLEARANCE);
        for (size_t i = 1; i < points.size(); ++i)
        {
            G3D::Vector3 const from(points[i - 1].x, points[i - 1].y, 0.0f);
            G3D::Vector3 const to(points[i].x, points[i].y, 0.0f);
            auto const segment = G3D::LineSegment::fromTwoPoints(from, to);
            double const distanceSquared =
                from == to ? (center - from).squaredMagnitude() : segment.distanceSquared(center);
            float const minimum = std::max(0.0f, clearance - TRIBUNAL_COLLISION_TOLERANCE);
            if (distanceSquared < minimum * minimum)
                return std::numeric_limits<float>::infinity();
            clearance = std::min(HoSTribunal::SMASH_CLEARANCE, std::max(clearance, (to - center).length()));
        }
    }
    return length;
}
void CollectTribunalHealerHazards(Player* bot, std::list<Creature*>& sources, std::list<Creature*>& gazes)
{
    bot->GetCreatureListWithEntryInGrid(sources, HoSTribunal::NPC_CUSTODIAN, HoSTribunal::LOCAL_SCAN_RANGE);
    sources.remove_if([bot](Creature const* source) { return !HoSTribunal::IsSmashSource(bot, source); });
    bot->GetCreatureListWithEntryInGrid(gazes, NPC_SEARING_GAZE_TRIGGER, HoSTribunal::LOCAL_SCAN_RANGE);
    gazes.remove_if([bot](Creature const* gaze)
                    { return !gaze->IsAlive() || !bot->IsInMap(gaze) || !bot->InSamePhase(gaze); });
}
bool IsTribunalHealAnchor(Player* bot, Unit* anchor)
{
    return anchor && anchor->IsPlayer() && anchor->IsAlive() && bot->IsInMap(anchor) && bot->InSamePhase(anchor);
}
char const* TribunalHealingPointRejection(PlayerbotAI* botAI, G3D::Vector3 const& point, Unit* healTarget)
{
    Player* bot = botAI->GetBot();
    Unit* tank = botAI->GetAiObjectContext()->GetValue<Unit*>("main tank")->Get();
    float const range = botAI->GetRange("heal") - 2.0f;
    if (!std::isfinite(range) || range <= 0.0f || !IsFiniteTribunalPoint(point) || !IsTribunalHealAnchor(bot, tank) ||
        (healTarget && !IsTribunalHealAnchor(bot, healTarget)))
        return "no_heal_anchor";

    for (Unit* anchor : {tank, healTarget})
    {
        if (!anchor)
            continue;
        if (anchor->GetExactDist(point.x, point.y, point.z) > range)
            return "heal_range";
        if (!bot->GetMap()->isInLineOfSight(point.x, point.y, point.z + bot->GetCollisionHeight(),
                                            anchor->GetPositionX(), anchor->GetPositionY(),
                                            anchor->GetPositionZ() + anchor->GetCollisionHeight(), bot->GetPhaseMask(),
                                            LINEOFSIGHT_ALL_CHECKS, VMAP::ModelIgnoreFlags::Nothing))
            return "heal_los";
    }
    return nullptr;
}
float MinimumTribunalPathClearance(Movement::PointsArray const& points, std::list<Creature*> const& sources)
{
    float clearance = std::numeric_limits<float>::infinity();
    for (Creature const* source : sources)
    {
        G3D::Vector3 const center(source->GetPositionX(), source->GetPositionY(), 0.0f);
        for (size_t i = 1; i < points.size(); ++i)
        {
            G3D::Vector3 const from(points[i - 1].x, points[i - 1].y, 0.0f);
            G3D::Vector3 const to(points[i].x, points[i].y, 0.0f);
            auto const segment = G3D::LineSegment::fromTwoPoints(from, to);
            double const distanceSquared =
                from == to ? (center - from).squaredMagnitude() : segment.distanceSquared(center);
            clearance = std::min(clearance, static_cast<float>(std::sqrt(distanceSquared)));
        }
    }
    return clearance;
}
char const* TribunalHealerPathRejection(PlayerbotAI* botAI, Movement::PointsArray const& points,
                                        std::list<Creature*> const& sources, std::list<Creature*> const& gazes,
                                        Unit* healTarget, Unit* retreatTarget, float& length)
{
    Player* bot = botAI->GetBot();
    if (points.size() < 2 || !IsFiniteTribunalPoint(points.front()))
        return "path_start";
    G3D::Vector3 const start(bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ());
    if ((points.front() - start).length() > TRIBUNAL_PATH_START_TOLERANCE)
        return "path_start";
    length = TribunalSmashEscapePathLength(points, {}, start.z);
    if (!std::isfinite(length))
        return "floor_or_length";
    if (!std::isfinite(TribunalSmashEscapePathLength(points, sources, start.z)))
        return "smash";
    if (!std::isfinite(TribunalGazeEscapePathLength(points, gazes, start.z)))
        return "gaze";
    if (char const* reason = TribunalHealingPointRejection(botAI, points.back(), healTarget))
        return reason;

    bool const alreadyClear = std::all_of(sources.begin(), sources.end(), [bot](Creature const* source)
                                          { return bot->GetExactDist2d(source) >= HoSTribunal::SMASH_CLEARANCE; });
    if (alreadyClear && retreatTarget && retreatTarget->IsInWorld() && bot->IsInMap(retreatTarget) &&
        bot->InSamePhase(retreatTarget) &&
        retreatTarget->GetExactDist2d(points.back().x, points.back().y) < bot->GetExactDist2d(retreatTarget) + 1.0f)
        return "retreat_progress";
    return nullptr;
}
uint32 TribunalHealerGazeTier(PlayerbotAI* botAI, Movement::PointsArray const& points,
                              std::list<Creature*> const& sources, float startZ)
{
    if (!std::isfinite(TribunalSmashEscapePathLength(points, sources, startZ)))
        return 2;
    return TribunalHealingPointRejection(botAI, points.back(), nullptr) ? 1 : 0;
}
template <typename DestinationCheck>
char const* FindTribunalHealerPath(PlayerbotAI* botAI, Unit* healTarget, Unit* retreatTarget,
                                   Movement::PointsArray& points, float& length, bool traceCandidates,
                                   DestinationCheck const& checkDestination)
{
    PerfMonitorScope scope(sPerfMonitor.acquire(PERF_MON_ACTION, "tribunal healer path selector"));
    Player* bot = botAI->GetBot();
    std::list<Creature*> sources;
    std::list<Creature*> gazes;
    CollectTribunalHealerHazards(bot, sources, gazes);
    if (sources.empty() && gazes.empty())
        return "no_hazard";

    Unit* tank = botAI->GetAiObjectContext()->GetValue<Unit*>("main tank")->Get();
    float const healRange = botAI->GetRange("heal");
    if (!IsTribunalHealAnchor(bot, tank) || (healTarget && !IsTribunalHealAnchor(bot, healTarget)) ||
        !std::isfinite(healRange) || healRange <= 2.0f)
        return "no_heal_anchor";

    G3D::Vector3 const start(bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ());
    for (float radius : {5.0f, 10.0f, 15.0f})
    {
        float bestLength = std::numeric_limits<float>::infinity();
        for (uint32 direction = 0; direction < 16; ++direction)
        {
            float const angle = direction * 2.0f * float(M_PI) / 16.0f;
            G3D::Vector3 request(start.x + radius * std::cos(angle), start.y + radius * std::sin(angle), start.z);
            request.z = bot->GetMap()->GetHeight(bot->GetPhaseMask(), request.x, request.y, start.z + 2.0f, true, 6.0f);
            char const* reason = nullptr;
            Movement::PointsArray candidate;
            float candidateLength = std::numeric_limits<float>::infinity();
            if (!IsFiniteTribunalPoint(request) || request.z <= INVALID_HEIGHT || std::fabs(request.z - start.z) > 4.0f)
                reason = "height";
            else
            {
                PathGenerator path(bot);
                PerfMonitorScope navigation(sPerfMonitor.acquire(PERF_MON_ACTION, "tribunal healer navigation"));
                if (!path.CalculatePath(request.x, request.y, request.z) || path.GetPathType() != PATHFIND_NORMAL ||
                    path.GetPath().size() < 2)
                    reason = "path_type";
                else
                    candidate = path.GetPath();
            }
            if (!reason)
            {
                if (!IsFiniteTribunalPoint(candidate.front()) ||
                    (candidate.front() - start).length() > TRIBUNAL_PATH_START_TOLERANCE)
                    reason = "path_start";
                else
                {
                    candidate.front() = start;
                    reason = TribunalHealerPathRejection(botAI, candidate, sources, gazes, healTarget, retreatTarget,
                                                         candidateLength);
                }
            }
            if (!reason)
                reason = checkDestination(candidate.back());
            if (!reason)
            {
                for (size_t i = 1; i < candidate.size(); ++i)
                {
                    auto const& from = candidate[i - 1];
                    G3D::Vector3 checked = candidate[i];
                    if (!bot->GetMap()->CheckCollisionAndGetValidCoords(bot, from.x, from.y, from.z, checked.x,
                                                                        checked.y, checked.z) ||
                        !IsFiniteTribunalPoint(checked) ||
                        (checked - candidate[i]).length() > TRIBUNAL_COLLISION_TOLERANCE)
                    {
                        reason = "collision";
                        break;
                    }
                }
            }
            if (traceCandidates)
            {
                auto const end = candidate.empty() ? request : candidate.back();
                Unit* tank = botAI->GetAiObjectContext()->GetValue<Unit*>("main tank")->Get();
                float smashDistance = std::numeric_limits<float>::infinity();
                float gazeDistance = std::numeric_limits<float>::infinity();
                for (Creature const* source : sources)
                    smashDistance = std::min(smashDistance, source->GetExactDist2d(end.x, end.y));
                for (Creature const* gaze : gazes)
                    gazeDistance = std::min(gazeDistance, gaze->GetExactDist2d(end.x, end.y));
                LOG_TRACE("playerbots.tribunaltaunt",
                          "tribunal-healer-candidate app_ms={} bot={} radius={} direction={} reason={} "
                          "request={:.3f},{:.3f},{:.3f} end={:.3f},{:.3f},{:.3f} length={:.3f} "
                          "smash_distance={:.3f} gaze_distance={:.3f} min_smash_distance={:.3f} "
                          "min_gaze_distance={:.3f} tank_distance={:.3f} heal_check={}",
                          getMSTime(), bot->GetGUID().ToString(), radius, direction, reason ? reason : "valid",
                          request.x, request.y, request.z, end.x, end.y, end.z, candidateLength, smashDistance,
                          gazeDistance, MinimumTribunalPathClearance(candidate, sources),
                          MinimumTribunalPathClearance(candidate, gazes),
                          tank ? tank->GetExactDist(end.x, end.y, end.z) : -1.0f,
                          TribunalHealingPointRejection(botAI, end, healTarget) ? "rejected" : "valid");
            }
            if (!reason && candidateLength < bestLength)
            {
                bestLength = candidateLength;
                points = std::move(candidate);
            }
        }
        if (!points.empty())
        {
            length = bestLength;
            return nullptr;
        }
    }
    return "no_safe_intersection";
}
struct MovementYieldVerdict
{
    bool canYield = false;
    MovementGeneratorType generator = IDLE_MOTION_TYPE;
    MovementIntent intent = MovementIntent::TACTICAL;
    std::string issuer;
};
MovementYieldVerdict JudgeMovementForCast(Player* bot, LastMovement const& lastMove)
{
    MovementYieldVerdict verdict;
    MotionMaster* mm = bot->GetMotionMaster();
    verdict.generator = mm ? mm->GetCurrentMovementGeneratorType() : IDLE_MOTION_TYPE;
    verdict.intent = lastMove.intent;
    verdict.issuer = lastMove.issuer;

    if (bot->GetVehicle())  // vehicles have their own cast path
        return verdict;

    if (verdict.generator == FOLLOW_MOTION_TYPE)
    {
        // Follow() never records a LastMovement and the player follow generator does not pause for
        // casting, so the generator itself has to go. FollowAction re-issues it after the cast.
        verdict.canYield = true;
        verdict.intent = MovementIntent::POSITIONING;
        verdict.issuer = "follow";
    }
    else if (verdict.generator == POINT_MOTION_TYPE && !bot->HasUnitState(UNIT_STATE_CHARGING))
    {
        // Every MovementAction::MoveTo() ends in a point movement and records who issued it.
        verdict.canYield = lastMove.intent == MovementIntent::POSITIONING;
    }
    // chase, knockback / falling, flight, charge: leave the movement alone

    return verdict;
}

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
        source.pos = {979.151000f,375.072000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{982.140000f,373.537000f,205.994000f},{982.915000f,373.139000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {979.151000f,375.072000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{982.915000f,373.139000f,205.994000f},{983.221000f,373.398000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {979.151000f,375.072000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.221000f,373.398000f,205.994000f},{983.238000f,373.380000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {979.151000f,375.072000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.238000f,373.380000f,205.994000f},{983.239000f,373.098000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {979.151000f,375.072000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.239000f,373.098000f,205.994000f},{983.362000f,373.208000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {980.362000f,374.996000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.362000f,373.208000f,205.994000f},{983.344000f,373.083000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {980.789000f,373.722000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.344000f,373.083000f,205.994000f},{983.399000f,373.158000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {980.789000f,373.722000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.399000f,373.158000f,205.994000f},{983.414000f,373.074000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {980.789000f,373.722000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.414000f,373.074000f,205.994000f},{983.438000f,373.106000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {980.789000f,373.722000f,205.994000f};
    assert(!finite(TribunalSmashEscapePathLength({{983.438000f,373.106000f,205.994000f},{983.444000f,373.070000f,205.994000f}}, sources, 205.994000f)));
    source.pos = {0,0,0};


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
