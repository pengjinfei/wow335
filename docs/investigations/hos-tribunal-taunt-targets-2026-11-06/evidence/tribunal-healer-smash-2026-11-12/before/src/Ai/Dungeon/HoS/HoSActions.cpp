/*
 * This file is part of the mod-playerbots module for AzerothCore. See AUTHORS file for Copyright
 * information; released under GNU GPL v2 license, redistribute/modify under version 2 of the License,
 * or (at your option) any later version.
 */

#include "HoSActions.h"

#include <algorithm>
#include <cmath>
#include <limits>
#include <list>

#include "AreaDefines.h"
#include "G3D/LineSegment.h"
#include "Group.h"
#include "InstanceScript.h"
#include "Log.h"
#include "MotionMaster.h"
#include "MoveSpline.h"
#include "PathGenerator.h"
#include "Playerbots.h"
#include "Spell.h"
#include "SpellAuraEffects.h"
#include "Timer.h"

namespace
{
constexpr uint32 SPELL_PETRIFYING_GRIP = 50836;
constexpr int32 STONED_STACKS = 5;
constexpr float TRIBUNAL_GAZE_CLEARANCE = 6.0f;
constexpr float TRIBUNAL_GAZE_ESCAPE_DISTANCE = 12.0f;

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

bool IsTribunalHandoffPointSafe(std::vector<Creature*> const& protectors, G3D::Vector3 const& point)
{
    // shortcut: screen current facing snapshots; live traces must verify turns during travel.
    constexpr float CLEAVE_REACH = 20.0f;
    Position const position(point.x, point.y, point.z);
    for (Creature const* protector : protectors)
        if (protector->GetExactDist2d(point.x, point.y) <= CLEAVE_REACH && protector->HasInArc(float(M_PI), &position))
            return false;
    return true;
}

float TribunalHandoffPathLength(Movement::PointsArray const& points, std::list<Creature*> const& gazes, float tankZ)
{
    constexpr float MAX_HANDOFF_PATH_LENGTH = 30.0f;
    constexpr float GAZE_CLEARANCE = 6.0f;
    constexpr float FLOOR_TOLERANCE = 4.0f;
    float length = 0.0f;
    for (size_t i = 1; i < points.size(); ++i)
    {
        G3D::Vector3 const& from = points[i - 1];
        G3D::Vector3 const& to = points[i];
        length += (to - from).length();
        if (length > MAX_HANDOFF_PATH_LENGTH || std::fabs(to.z - tankZ) > FLOOR_TOLERANCE)
            return std::numeric_limits<float>::infinity();
        G3D::Vector3 const start2d(from.x, from.y, 0.0f);
        G3D::Vector3 const end2d(to.x, to.y, 0.0f);
        auto const segment = G3D::LineSegment::fromTwoPoints(start2d, end2d);
        for (Creature const* gaze : gazes)
        {
            if (!gaze || !gaze->IsAlive())
                continue;
            G3D::Vector3 const center(gaze->GetPositionX(), gaze->GetPositionY(), 0.0f);
            double const distanceSquared =
                start2d == end2d ? (center - start2d).squaredMagnitude() : segment.distanceSquared(center);
            if (distanceSquared < GAZE_CLEARANCE * GAZE_CLEARANCE)
                return std::numeric_limits<float>::infinity();
        }
    }
    return length;
}

struct PetrificationWindow
{
    int32 nextTick = 0;
    int32 period = 0;
    int32 stacks = 0;

    int32 TimeLeft() const { return stacks < STONED_STACKS ? nextTick + (STONED_STACKS - 1 - stacks) * period : 0; }

    float Distance(float speed, int32 time) const
    {
        if (period <= 0)
            return speed * time / IN_MILLISECONDS;

        float distance = 0.0f;
        int32 untilTick = nextTick;
        for (int32 stack = stacks; stack < STONED_STACKS && time > 0; ++stack)
        {
            int32 const elapsed = std::min(untilTick, time);
            // Grip reduces run speed by another 20% of the unaffected speed each tick.
            distance += speed * (STONED_STACKS - stack) * elapsed / (STONED_STACKS - stacks);
            time -= elapsed;
            untilTick = period;
        }
        return distance / IN_MILLISECONDS;
    }
};

PetrificationWindow GetPetrificationWindow(Unit const* unit)
{
    if (AuraEffect const* effect = unit->GetAuraEffect(DEBUFF_GROUND_SLAM, EFFECT_0))
    {
        Aura const* grip = unit->GetAura(SPELL_PETRIFYING_GRIP);
        return {std::max(0, effect->GetPeriodicTimer()), effect->GetAmplitude(), grip ? grip->GetStackAmount() : 0};
    }
    return {};
}

G3D::Vector3 ReachableSpreadPoint(Movement::PointsArray const& points, G3D::Vector3 start, float distance)
{
    for (size_t i = 1; i < points.size(); ++i)
    {
        G3D::Vector3 const segment = points[i] - start;
        float const length = segment.length();
        if (distance < length)
            return start + segment * (distance / length);
        distance -= length;
        start = points[i];
    }
    return points.back();
}

G3D::Vector3 SpreadPeerPosition(Unit const* unit, int32 window)
{
    Movement::MoveSpline const& spline = *unit->movespline;
    if (spline.Finalized() || spline.onTransport || spline.isCyclic() || unit->HasUnitState(UNIT_STATE_NOT_MOVE))
        return {unit->GetPositionX(), unit->GetPositionY(), unit->GetPositionZ()};
    if (window < 0)
        return spline.FinalDestination();

    // shortcut: extrapolate the active spline without predicting future path changes.
    float const velocity = spline.Velocity();
    if (velocity <= 0.0f)
        return {unit->GetPositionX(), unit->GetPositionY(), unit->GetPositionZ()};
    float const distance = GetPetrificationWindow(unit).Distance(std::min(velocity, unit->GetSpeed(MOVE_RUN)), window);
    int32 const elapsed =
        static_cast<int32>(std::min(distance * IN_MILLISECONDS / velocity, static_cast<float>(spline.timeElapsed())));
    Movement::MoveSpline projected = spline;
    projected.updateState(elapsed);
    return projected.ComputePosition();
}
}  // namespace

bool ShatterSpreadAction::Execute(Event /*event*/)
{
    Unit* boss = AI_VALUE2(Unit*, "find target", "krystallus");
    if (!boss) { return false; }
    // The tank keeps him where he is; the others spread round them.
    bool const tank = PlayerbotAI::IsTank(bot);
    if (tank || boss->GetVictim() == bot)
    {
        LOG_INFO("playerbots", "krystallus-tank-hold app_ms={} bot={} role_tank={} victim_is_self={}", getMSTime(),
                 bot->GetName(), tank, boss->GetVictim() == bot);
        return false;
    }

    bool const slammed = bot->HasAura(SPELL_GROUND_SLAM) || bot->HasAura(DEBUFF_GROUND_SLAM);
    if (!slammed && !PlayerbotAI::IsRanged(bot) && !PlayerbotAI::IsHeal(bot))
        return false;
    float const radius = slammed ? 40.0f : 20.0f;
    float currentNearest = std::numeric_limits<float>::max();
    GuidVector const members = AI_VALUE(GuidVector, "group members");
    for (auto const& member : members)
    {
        Unit* unit = botAI->GetUnit(member);
        if (unit && unit != bot)
            currentNearest = std::min(currentNearest, bot->GetExactDist2d(unit));
    }

    if (currentNearest >= radius)
        return false;
    auto const priority = MovementPriority::MOVEMENT_COMBAT;
    UpdateMovementState();
    if (!IsMovingAllowed() || bot->HasUnitState(UNIT_STATE_NOT_MOVE) || bot->HasUnitFlag(UNIT_FLAG_DISABLE_MOVE) ||
        bot->IsMovementPreventedByCasting() || bot->GetVehicle() || bot->GetDirectTransport() ||
        IsWaitingForLastMove(priority))
        return false;

    PetrificationWindow const petrification = GetPetrificationWindow(bot);
    int32 const window = petrification.period > 0 ? petrification.TimeLeft() : -1;
    float const budget = window >= 0 ? petrification.Distance(bot->GetSpeed(MOVE_RUN), window) : 0.0f;
    G3D::Vector3 const start(bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ());
    std::vector<std::pair<Unit*, G3D::Vector3>> peers;
    peers.reserve(members.size());
    float currentScore = currentNearest;
    for (auto const& member : members)
    {
        Unit* unit = botAI->GetUnit(member);
        if (!unit || unit == bot)
            continue;
        G3D::Vector3 const position = SpreadPeerPosition(unit, window);
        peers.emplace_back(unit, position);
        currentScore = std::min(currentScore, std::hypot(position.x - start.x, position.y - start.y));
    }

    // Spread on Krystallus' platform only: stepping away from the nearest member without bounds took bots over its
    // edge, they fell among the Crystalline Shardlings below and died where the group could not reach them (full
    // runs 2333, 2334). Of the points a step away, the one farthest from every member, within reach of the boss and
    // on the bot's own level (no drop). Bound to his level instead, bots standing 30 yd down the slope had no point to
    // go to, stood together and four died to one Shatter (run 2341).
    constexpr float SPREAD_STEP = 5.0f;
    constexpr float SPREAD_SHORT_STEP = 2.5f;
    constexpr float SPREAD_PREPARATION_STEP = 1.25f;
    constexpr int SPREAD_DIRECTIONS = 12;
    constexpr int SPREAD_STANDARD_CANDIDATES = 4 * SPREAD_DIRECTIONS;
    constexpr float SPREAD_BOUNDARY_INSET = 0.01f;
    constexpr float SPREAD_BOSS_RANGE = 35.0f;
    constexpr float SPREAD_MAX_DROP = 1.0f;
    constexpr float SPREAD_MAX_CLIMB = 2.0f;
    float const minZ = std::min(bot->GetPositionZ(), boss->GetPositionZ()) - SPREAD_MAX_DROP;
    float const maxZ = bot->GetPositionZ() + SPREAD_MAX_CLIMB;
    auto const validGround = [&](float z) { return z > INVALID_HEIGHT && z >= minZ && z <= maxZ; };
    float const bossDistance = bot->GetExactDist2d(boss);
    // A knockback can put us outside the ring; spread without moving any farther from the boss.
    float const bossRange = std::max(SPREAD_BOSS_RANGE, bossDistance);
    uint32 rangeRejected = 0;
    uint32 groundRejected = 0;
    uint32 pathRejected = 0;
    float bestScore = -1.0f;
    float bestStep = 0.0f;
    G3D::Vector3 bestReachable(0.0f, 0.0f, 0.0f);
    G3D::Vector3 bestEnd(0.0f, 0.0f, 0.0f);
    G3D::Vector3 bestRequest(0.0f, 0.0f, 0.0f);
    Movement::PointsArray bestPath;
    bool bestArc = false;
    for (int i = 0; i < SPREAD_STANDARD_CANDIDATES + SPREAD_DIRECTIONS; ++i)
    {
        if (i % SPREAD_DIRECTIONS == 0 && !bestPath.empty() && bestReachable == bestEnd)
            break;
        bool const preparationStep = i >= SPREAD_STANDARD_CANDIDATES;
        if (i == SPREAD_STANDARD_CANDIDATES &&
            (slammed || !bestPath.empty() || bot->getClass() != CLASS_SHAMAN || !PlayerbotAI::IsRangedDps(bot) ||
             PlayerbotAI::IsHeal(bot) || AI_VALUE(Unit*, "current target")))
            break;

        // A shorter step can stay on the platform when both full-length passes fail on the slope.
        float const step = preparationStep             ? SPREAD_PREPARATION_STEP
                           : i < 2 * SPREAD_DIRECTIONS ? SPREAD_STEP
                                                       : SPREAD_SHORT_STEP;
        bool const arc = (i / SPREAD_DIRECTIONS) % 2 != 0;
        // Keep a last-resort preparation step from moving farther out before the knockback.
        float const candidateRange = preparationStep ? bossDistance : bossRange;
        float const angle = (i % SPREAD_DIRECTIONS) * float(M_PI) / 6.0f;
        float x = bot->GetPositionX() + step * std::cos(angle);
        float y = bot->GetPositionY() + step * std::sin(angle);
        float const candidateDistance = boss->GetExactDist2d(x, y);
        if (candidateDistance > candidateRange)
        {
            if (!arc)
            {
                ++rangeRejected;
                continue;
            }
            // At the ring, a straight step can approach the tank; try sliding along the same boundary instead.
            float const scale = (bossRange - SPREAD_BOUNDARY_INSET) / candidateDistance;
            x = boss->GetPositionX() + (x - boss->GetPositionX()) * scale;
            y = boss->GetPositionY() + (y - boss->GetPositionY()) * scale;
        }
        else if (arc)
        {
            continue;
        }
        float const ground = bot->GetMap()->GetHeight(bot->GetPhaseMask(), x, y, bot->GetPositionZ() + 2.0f, true, 6.0f);
        // Never lower than where the bot stands: step by step down the slope leads to the Shardlings below. Nor up:
        // climbing the rocks round his room the tank reached ground the collision model lacks and fell from z 221
        // through the map (runs 2334, 2343, 2350).
        if (!validGround(ground))
        {
            ++groundRejected;
            continue;
        }

        PathGenerator path(bot);
        if (!path.CalculatePath(x, y, ground) || path.GetPathType() != PATHFIND_NORMAL || path.GetPath().size() < 2)
        {
            ++pathRejected;
            continue;
        }
        auto const& points = path.GetPath();
        auto const& end = points.back();
        // Even a NORMAL path can end on a different polygon from the requested point.
        if (boss->GetExactDist2d(end.x, end.y) > candidateRange ||
            bot->GetExactDist2d(end.x, end.y) > step + SPREAD_BOUNDARY_INSET ||
            !std::all_of(points.begin(), points.end(),
                         [&](G3D::Vector3 const& point) { return validGround(point.z); }) ||
            !validGround(bot->GetMap()->GetHeight(bot->GetPhaseMask(), end.x, end.y, maxZ, true, 6.0f)) ||
            IsDuplicateMove(end.x, end.y, end.z))
        {
            ++pathRejected;
            continue;
        }
        G3D::Vector3 const reachable = window >= 0 ? ReachableSpreadPoint(points, start, budget) : end;
        float nearest = std::numeric_limits<float>::max();
        float nearestCurrent = std::numeric_limits<float>::max();
        for (auto const& [unit, position] : peers)
        {
            nearestCurrent = std::min(nearestCurrent, unit->GetExactDist2d(reachable.x, reachable.y));
            nearest = std::min(nearest, std::hypot(position.x - reachable.x, position.y - reachable.y));
        }
        nearest = std::min(nearest, nearestCurrent);
        if (nearestCurrent > currentNearest && nearest > currentScore && nearest > bestScore)
        {
            bestScore = nearest;
            bestStep = step;
            bestReachable = reachable;
            bestEnd = end;
            bestRequest = G3D::Vector3(x, y, ground);
            bestPath = points;
            bestArc = arc;
        }
    }
    bool moved = false;
    G3D::Vector3 splineEnd(0.0f, 0.0f, 0.0f);
    if (!bestPath.empty())
    {
        // MoveSplinePath pathfinds again for two points. Split the existing segment to keep the scored endpoint.
        if (bestPath.size() == 2)
            bestPath.insert(bestPath.begin() + 1, (bestPath.front() + bestEnd) * 0.5f);
        float length = 0.0f;
        for (size_t i = 1; i < bestPath.size(); ++i)
            length += (bestPath[i] - bestPath[i - 1]).length();
        if (bot->IsSitState())
            bot->SetStandState(UNIT_STAND_STATE_STAND);
        uint32 const previousSpline = bot->movespline->GetId();
        bot->GetMotionMaster()->Clear();
        bot->GetMotionMaster()->MoveSplinePath(&bestPath);
        moved = bot->movespline->GetId() != previousSpline && !bot->movespline->Finalized();
        if (moved)
        {
            splineEnd = bot->movespline->FinalDestination();
            float const delay = std::clamp(IN_MILLISECONDS * MoveDelay(length), 0.0f,
                                           static_cast<float>(sPlayerbotAIConfig.MaxWaitForMove));
            RecordLastMovement(bot->GetMapId(), bestEnd.x, bestEnd.y, bestEnd.z, delay, priority);
        }
    }
    LOG_INFO("playerbots",
             "krystallus-spread app_ms={} bot={} pos=({:.2f},{:.2f},{:.2f}) boss_dist={:.2f} "
             "nearest={:.2f} range_rejected={} ground_rejected={} best={:.2f} "
             "dest=({:.2f},{:.2f}) moved={} slammed={} speed={:.2f} can_move={} score_before={:.2f} "
             "arc={} boss_pos=({:.2f},{:.2f},{:.2f}) path_rejected={} "
             "request=({:.2f},{:.2f},{:.2f}) nav_z={:.2f} spline_end=({:.2f},{:.2f},{:.2f}) "
             "stone_ms={} budget={:.2f} reachable=({:.2f},{:.2f},{:.2f}) step={:.2f}",
             getMSTime(), bot->GetName(), bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ(), bossDistance,
             currentNearest, rangeRejected, groundRejected, bestScore, bestEnd.x, bestEnd.y, moved, slammed,
             bot->GetSpeed(MOVE_RUN), botAI->CanMove(), currentScore, bestArc, boss->GetPositionX(),
             boss->GetPositionY(), boss->GetPositionZ(), pathRejected, bestRequest.x, bestRequest.y, bestRequest.z,
             bestEnd.z, splineEnd.x, splineEnd.y, splineEnd.z, window, budget, bestReachable.x, bestReachable.y,
             bestReachable.z, bestStep);
    return moved;
}

bool AvoidLightningRingAction::Execute(Event /*event*/)
{
    Unit* boss = AI_VALUE2(Unit*, "find target", "sjonnir the ironshaper");
    if (!boss) { return false; }

    float distance = bot->GetExactDist2d(boss->GetPosition());
    float radius = 10.0f;
    float distanceExtra = 2.0f;

    if (distance < radius + distanceExtra)
    {
        return MoveAway(boss, radius + distanceExtra - distance);
    }

    return false;
}

bool TribunalLosReacquireAction::Execute(Event /*event*/)
{
    Unit* target = FindTribunalLosReacquireTarget(botAI);
    if (!target)
        return false;

    Unit* victim = target->GetVictim();
    float healerDistance = -1.0f;
    if (Group* group = bot->GetGroup())
    {
        for (GroupReference* ref = group->GetFirstMember(); ref; ref = ref->next())
        {
            Player* member = ref->GetSource();
            if (!member || !member->IsAlive() || member->GetMapId() != bot->GetMapId() || !PlayerbotAI::IsHeal(member))
                continue;

            float const distance = target->GetExactDist(member);
            if (healerDistance < 0.0f || distance < healerDistance)
                healerDistance = distance;
        }
    }

    float const botX = bot->GetPositionX();
    float const botY = bot->GetPositionY();
    float const botZ = bot->GetPositionZ();
    float const targetX = target->GetPositionX();
    float const targetY = target->GetPositionY();
    float const targetZ = target->GetPositionZ();
    bool const moved = ReachCombatTo(target);
    LOG_INFO("playerbots", "tribunal-los-reacquire app_ms={} bot={} target={} victim_low={} healer_dist={:.2f} "
                           "bot_pos={:.2f},{:.2f},{:.2f} target_pos={:.2f},{:.2f},{:.2f} moved={}",
             getMSTime(), bot->GetName(), target->GetEntry(), victim ? victim->GetGUID().GetCounter() : 0,
             healerDistance, botX, botY, botZ, targetX, targetY, targetZ, moved);
    return moved;
}

bool TribunalRangedLosRegainAction::Execute(Event /*event*/)
{
    Unit* target = FindTribunalRangedLosRegainTarget(botAI);
    if (!target)
        return false;

    // The main tank is in melee with the fight, so standing near it restores LOS
    // without choosing a target or threat for the bot.
    Unit* tank = AI_VALUE(Unit*, "main tank");
    if (!tank || !tank->IsAlive() || tank->GetMapId() != bot->GetMapId() || bot->GetExactDist(tank) > 60.0f)
    {
        LOG_INFO("playerbots", "tribunal-ranged-los-regain app_ms={} bot={} target={} target_dist={:.1f} "
                               "tank=none moved=false",
                 getMSTime(), bot->GetName(), target->GetEntry(), bot->GetExactDist(target));
        return false;
    }

    float const tankDistance = bot->GetExactDist(tank);
    bool const moved = MoveNear(tank, 8.0f);
    LOG_INFO("playerbots", "tribunal-ranged-los-regain app_ms={} bot={} target={} target_dist={:.1f} "
                           "tank_dist={:.1f} bot_pos={:.1f},{:.1f},{:.1f} moved={}",
             getMSTime(), bot->GetName(), target->GetEntry(), bot->GetExactDist(target), tankDistance,
             bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ(), moved);
    return moved;
}

bool TribunalFleeSearingGazeAction::Execute(Event /*event*/)
{
    uint32 const started = getMSTime();
    Creature* gaze = bot->FindNearestCreature(NPC_SEARING_GAZE_TRIGGER, 5.0f);
    if (!gaze)
    {
        LOG_TRACE("playerbots.tribunaltaunt", "tribunal-gaze-action app_ms={} bot={} guid={} result=no_gaze", started,
                  bot->GetName(), bot->GetGUID().ToString());
        return false;
    }

    LOG_TRACE("playerbots.tribunaltaunt",
              "tribunal-gaze-action app_ms={} bot={} guid={} result=begin gaze={} distance2d={:.3f}", started,
              bot->GetName(), bot->GetGUID().ToString(), gaze->GetGUID().ToString(), bot->GetExactDist2d(gaze));
    auto const finish = [&](char const* reason, bool moved)
    {
        auto const end = bot->movespline->FinalDestination();
        LOG_TRACE("playerbots.tribunaltaunt",
                  "tribunal-gaze-action app_ms={} started_ms={} bot={} guid={} result=end gaze={} reason={} moved={} "
                  "spline={} spline_finalized={} spline_end={:.3f},{:.3f},{:.3f}",
                  getMSTime(), started, bot->GetName(), bot->GetGUID().ToString(), gaze->GetGUID().ToString(), reason,
                  moved, bot->movespline->GetId(), bot->movespline->Finalized(), end.x, end.y, end.z);
        return moved;
    };
    auto const priority = MovementPriority::MOVEMENT_COMBAT;
    UpdateMovementState();
    if (!IsMovingAllowed() || bot->HasUnitState(UNIT_STATE_NOT_MOVE) || bot->HasUnitFlag(UNIT_FLAG_DISABLE_MOVE) ||
        bot->GetVehicle() || bot->GetDirectTransport())
        return finish("movement_blocked", false);
    if (bot->IsMovementPreventedByCasting())
        return finish("casting", false);
    if (IsWaitingForLastMove(priority))
        return finish("previous_move_pending", false);

    constexpr uint32 CANDIDATE_COUNT = 16;
    constexpr float PATH_START_TOLERANCE = 1.0f;
    constexpr float FLOOR_TOLERANCE = 4.0f;
    constexpr float COLLISION_TOLERANCE = 0.1f;
    std::list<Creature*> gazes;
    bot->GetCreatureListWithEntryInGrid(gazes, NPC_SEARING_GAZE_TRIGGER, 30.0f + TRIBUNAL_GAZE_CLEARANCE);
    gazes.remove(gaze);
    gazes.remove_if(
        [this](Creature const* other)
        {
            return !other->IsAlive() || !bot->IsInMap(other) ||
                   std::fabs(other->GetPositionZ() - bot->GetPositionZ()) > TRIBUNAL_GAZE_CLEARANCE;
        });
    gazes.push_front(gaze);
    G3D::Vector3 const start(bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ());
    Movement::PointsArray points;
    float length = 0.0f;
    float const startAngle = gaze->GetAngle(bot);
    for (uint32 i = 0; i < CANDIDATE_COUNT; ++i)
    {
        int32 const offset = int32((i + 1) / 2) * (i % 2 ? 1 : -1);
        float const angle = startAngle + offset * 2.0f * float(M_PI) / CANDIDATE_COUNT;
        float const x = gaze->GetPositionX() + TRIBUNAL_GAZE_ESCAPE_DISTANCE * std::cos(angle);
        float const y = gaze->GetPositionY() + TRIBUNAL_GAZE_ESCAPE_DISTANCE * std::sin(angle);
        float const z = bot->GetMap()->GetHeight(bot->GetPhaseMask(), x, y, bot->GetPositionZ() + 2.0f, true, 6.0f);
        if (z <= INVALID_HEIGHT || std::fabs(z - bot->GetPositionZ()) > FLOOR_TOLERANCE)
            continue;

        PathGenerator path(bot);
        if (!path.CalculatePath(x, y, z) || path.GetPathType() != PATHFIND_NORMAL || path.GetPath().size() < 2)
            continue;
        Movement::PointsArray candidate = path.GetPath();
        if ((candidate.front() - start).length() > PATH_START_TOLERANCE)
            continue;
        candidate.front() = start;
        G3D::Vector3 const& end = candidate.back();
        float const candidateLength = TribunalGazeEscapePathLength(candidate, gazes, bot->GetPositionZ());
        if (!std::isfinite(candidateLength) || !IsSameFloorDestination(end.x, end.y, end.z, true))
            continue;

        bool collisionFree = true;
        for (size_t j = 1; j < candidate.size(); ++j)
        {
            G3D::Vector3 const& from = candidate[j - 1];
            G3D::Vector3 checked = candidate[j];
            if (!bot->GetMap()->CheckCollisionAndGetValidCoords(bot, from.x, from.y, from.z, checked.x, checked.y,
                                                                checked.z) ||
                (checked - candidate[j]).length() > COLLISION_TOLERANCE)
            {
                collisionFree = false;
                break;
            }
        }
        LOG_TRACE("playerbots.tribunaltaunt",
                  "tribunal-gaze-route app_ms={} bot={} guid={} candidate={} collision_free={} "
                  "request={:.3f},{:.3f},{:.3f} end={:.3f},{:.3f},{:.3f} path_length={:.3f} gaze_distance={:.3f}",
                  getMSTime(), bot->GetName(), bot->GetGUID().ToString(), i, collisionFree, x, y, z, end.x, end.y,
                  end.z, candidateLength, gaze->GetExactDist2d(end.x, end.y));
        if (!collisionFree)
            continue;
        if (IsDuplicateMove(end.x, end.y, end.z))
            continue;
        points = candidate;
        length = candidateLength;
        break;
    }
    if (points.empty())
        return finish("no_safe_path", false);

    G3D::Vector3 const end = points.back();
    // Preserve the validated path; two-point MoveSplinePath would calculate another path.
    if (points.size() == 2)
        points.insert(points.begin() + 1, (points.front() + end) * 0.5f);
    if (bot->IsSitState())
        bot->SetStandState(UNIT_STAND_STATE_STAND);
    uint32 const previousSpline = bot->movespline->GetId();
    bot->GetMotionMaster()->Clear();
    bot->GetMotionMaster()->MoveSplinePath(&points);
    if (bot->movespline->GetId() == previousSpline || bot->movespline->Finalized())
        return finish("spline_not_started", false);
    G3D::Vector3 const actualEnd = bot->movespline->FinalDestination();
    if ((actualEnd - end).length() > COLLISION_TOLERANCE ||
        std::any_of(gazes.begin(), gazes.end(), [&](Creature const* other)
                    { return other->GetExactDist2d(actualEnd.x, actualEnd.y) < TRIBUNAL_GAZE_CLEARANCE; }))
    {
        bot->GetMotionMaster()->Clear();
        bot->StopMoving();
        return finish("spline_endpoint_rejected", false);
    }
    float const delay =
        std::clamp(IN_MILLISECONDS * MoveDelay(length), 0.0f, static_cast<float>(sPlayerbotAIConfig.MaxWaitForMove));
    RecordLastMovement(bot->GetMapId(), end.x, end.y, end.z, delay, priority);
    return finish("started", true);
}

bool TribunalBringProtectorToTankAction::isUseful()
{
    constexpr uint32 TRIBUNAL_BOSS_INDEX = 2;
    InstanceScript const* instance = bot->GetInstanceScript();
    bool const active = bot->GetMapId() == MAP_HALLS_OF_STONE && bot->IsAlive() && bot->IsInCombat() &&
                        PlayerbotAI::IsRangedDps(bot) && !PlayerbotAI::IsHeal(bot) && !PlayerbotAI::IsTank(bot) &&
                        instance && instance->GetBossState(TRIBUNAL_BOSS_INDEX) == IN_PROGRESS;
    if (!active || _instanceId != bot->GetInstanceId())
    {
        _pendingProtectors.clear();
        _instanceId = bot->GetInstanceId();
    }
    return active && (!_pendingProtectors.empty() || AI_VALUE(uint8, "my attacker count") > 0);
}

bool TribunalBringProtectorToTankAction::Execute(Event /*event*/)
{
    constexpr uint32 NPC_DARK_RUNE_PROTECTOR = 27983;
    constexpr float PROTECTOR_RANGE = 15.0f;
    Unit const* tank = AI_VALUE(Unit*, "main tank");
    if (!tank || tank == bot || !tank->IsAlive() || !bot->IsInMap(tank))
    {
        _pendingProtectors.clear();
        return false;
    }

    std::erase_if(_pendingProtectors,
                  [this](ObjectGuid guid)
                  {
                      Unit* protector = botAI->GetUnit(guid);
                      bool const unavailable = !protector || !protector->IsAlive() || !bot->IsInMap(protector);
                      if (unavailable)
                          LOG_DEBUG("playerbots",
                                    "tribunal-protector-handoff app_ms={} bot={} protector={} "
                                    "state=released reason=dead_or_missing",
                                    getMSTime(), bot->GetName(), guid.GetCounter());
                      return unavailable;
                  });
    for (Unit const* attacker : bot->getAttackers())
    {
        if (attacker && attacker->GetEntry() == NPC_DARK_RUNE_PROTECTOR && attacker->IsAlive() &&
            attacker->GetVictim() == bot && bot->IsInMap(attacker) && bot->GetExactDist(attacker) <= PROTECTOR_RANGE &&
            bot->IsWithinLOSInMap(attacker))
        {
            if (std::find(_pendingProtectors.begin(), _pendingProtectors.end(), attacker->GetGUID()) ==
                _pendingProtectors.end())
            {
                _pendingProtectors.push_back(attacker->GetGUID());
                LOG_DEBUG("playerbots", "tribunal-protector-handoff app_ms={} bot={} protector={} state=tracking",
                          getMSTime(), bot->GetName(), attacker->GetGUID().GetCounter());
            }
        }
    }
    if (_pendingProtectors.empty())
        return false;

    ObjectGuid const protectorGuid = _pendingProtectors.front();
    SetDuration(sPlayerbotAIConfig.ReactDelay);
    bot->AttackStop();
    bool cancelled = false;
    for (CurrentSpellTypes type : {CURRENT_GENERIC_SPELL, CURRENT_CHANNELED_SPELL, CURRENT_AUTOREPEAT_SPELL})
    {
        Spell const* cast = bot->GetCurrentSpell(type);
        if (!cast)
            continue;
        if (cast->GetSpellInfo()->IsPositive())
            return true;
        uint32 const spell = cast->GetSpellInfo()->Id;
        bot->InterruptSpell(type);
        if (bot->GetCurrentSpell(type))
            return true;
        cancelled = true;
        LOG_DEBUG("playerbots", "tribunal-protector-handoff app_ms={} bot={} protector={} cancelled_spell={}",
                  getMSTime(), bot->GetName(), protectorGuid.GetCounter(), spell);
    }

    constexpr float FLANK_OFFSET = 4.0f;
    constexpr float MAX_HANDOFF_PATH_LENGTH = 30.0f;
    constexpr float GAZE_CLEARANCE = 6.0f;
    constexpr float FLOOR_TOLERANCE = 4.0f;
    auto const priority = MovementPriority::MOVEMENT_COMBAT;
    if (!bot->IsWithinLOSInMap(tank) || bot->GetExactDist2d(tank) > MAX_HANDOFF_PATH_LENGTH ||
        std::fabs(bot->GetPositionZ() - tank->GetPositionZ()) > FLOOR_TOLERANCE || bot->GetVehicle() ||
        bot->GetDirectTransport() || bot->IsMovementPreventedByCasting() || !IsMovingAllowed() ||
        bot->HasUnitFlag(UNIT_FLAG_DISABLE_MOVE) || IsWaitingForLastMove(priority) ||
        (cancelled && bot->GetHealthPct() < sPlayerbotAIConfig.CriticalHealth))
        return true;

    std::list<Creature*> nearby;
    tank->GetCreatureListWithEntryInGrid(nearby, NPC_DARK_RUNE_PROTECTOR, MAX_HANDOFF_PATH_LENGTH + 20.0f);
    std::vector<Creature*> protectors;
    for (Creature* protector : nearby)
        if (protector->IsAlive() && protector->IsInCombat() && bot->IsInMap(protector) &&
            std::fabs(protector->GetPositionZ() - tank->GetPositionZ()) <= FLOOR_TOLERANCE)
            protectors.push_back(protector);

    auto const tracePosition = [this, tank, &protectors](char const* stage, G3D::Vector3 const& point)
    {
        if (!sLog->ShouldLog("playerbots.tribunaltaunt", LOG_LEVEL_TRACE))
            return;
        uint32 const traceTime = getMSTime();
        auto const tankEnd = tank->movespline->Initialized()
                                 ? tank->movespline->FinalDestination()
                                 : G3D::Vector3(tank->GetPositionX(), tank->GetPositionY(), tank->GetPositionZ());
        LOG_TRACE("playerbots.tribunaltaunt",
                  "tribunal-handoff-position app_ms={} instance={} bot={} tank={} stage={} pending={} "
                  "bot_pos={:.3f},{:.3f},{:.3f} tank_pos={:.3f},{:.3f},{:.3f} tank_target={} "
                  "tank_moving={} tank_spline={} tank_spline_active={} tank_end={:.3f},{:.3f},{:.3f} "
                  "point={:.3f},{:.3f},{:.3f} point_tank_dist2d={:.3f} bot_spline={} bot_spline_active={}",
                  traceTime, bot->GetInstanceId(), bot->GetGUID().ToString(), tank->GetGUID().ToString(), stage,
                  _pendingProtectors.size(), bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ(),
                  tank->GetPositionX(), tank->GetPositionY(), tank->GetPositionZ(), tank->GetTarget().ToString(),
                  tank->isMoving(), tank->movespline->GetId(), !tank->movespline->Finalized(), tankEnd.x, tankEnd.y,
                  tankEnd.z, point.x, point.y, point.z, tank->GetExactDist2d(point.x, point.y),
                  bot->movespline->GetId(), !bot->movespline->Finalized());
        Position const position(point.x, point.y, point.z);
        for (Creature const* protector : protectors)
        {
            Unit const* victim = protector->GetVictim();
            LOG_TRACE("playerbots.tribunaltaunt",
                      "tribunal-handoff-guard app_ms={} instance={} bot={} stage={} guard={} victim={} "
                      "pending={} pos={:.3f},{:.3f},{:.3f} facing={:.5f} moving={} point_dist2d={:.3f} "
                      "point_in_front={} tank_dist3d={:.3f} tank_melee={} bot_dist3d={:.3f}",
                      traceTime, bot->GetInstanceId(), bot->GetGUID().ToString(), stage,
                      protector->GetGUID().ToString(), victim ? victim->GetGUID().ToString() : "none",
                      std::find(_pendingProtectors.begin(), _pendingProtectors.end(), protector->GetGUID()) !=
                          _pendingProtectors.end(),
                      protector->GetPositionX(), protector->GetPositionY(), protector->GetPositionZ(),
                      protector->GetOrientation(), protector->isMoving(), protector->GetExactDist2d(point.x, point.y),
                      protector->HasInArc(float(M_PI), &position), tank->GetExactDist(protector),
                      tank->IsWithinMeleeRange(protector), bot->GetExactDist(protector));
        }
    };
    G3D::Vector3 const current(bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ());
    tracePosition("evaluate", current);
    if (bot->GetExactDist2d(tank) <= FLANK_OFFSET + 1.0f && IsTribunalHandoffPointSafe(protectors, current))
    {
        bool const allOnTank = std::all_of(_pendingProtectors.begin(), _pendingProtectors.end(),
                                           [this, tank](ObjectGuid guid)
                                           {
                                               Unit* protector = botAI->GetUnit(guid);
                                               return protector && protector->GetVictim() == tank;
                                           });
        if (allOnTank && !bot->isMoving())
        {
            for (ObjectGuid guid : _pendingProtectors)
                LOG_DEBUG("playerbots",
                          "tribunal-protector-handoff app_ms={} bot={} protector={} "
                          "state=confirmed victim={} tank={}",
                          getMSTime(), bot->GetName(), guid.GetCounter(), tank->GetGUID().GetCounter(),
                          tank->GetGUID().GetCounter());
            _pendingProtectors.clear();
            return false;
        }
        LOG_DEBUG("playerbots",
                  "tribunal-protector-handoff app_ms={} bot={} protector={} "
                  "state=waiting pending={} all_on_tank={}",
                  getMSTime(), bot->GetName(), protectorGuid.GetCounter(), _pendingProtectors.size(), allOnTank);
        return true;
    }

    std::list<Creature*> gazes;
    bot->GetCreatureListWithEntryInGrid(gazes, NPC_SEARING_GAZE_TRIGGER, MAX_HANDOFF_PATH_LENGTH + GAZE_CLEARANCE);
    Movement::PointsArray points;
    float length = std::numeric_limits<float>::infinity();
    constexpr uint32 CANDIDATE_COUNT = 8;
    float const startAngle = tank->GetAngle(bot);
    for (uint32 i = 0; i < CANDIDATE_COUNT; ++i)
    {
        float const angle = startAngle + i * 2.0f * float(M_PI) / CANDIDATE_COUNT;
        float const x = tank->GetPositionX() + FLANK_OFFSET * std::cos(angle);
        float const y = tank->GetPositionY() + FLANK_OFFSET * std::sin(angle);
        float const z = bot->GetMap()->GetHeight(bot->GetPhaseMask(), x, y, tank->GetPositionZ() + 2.0f, true, 6.0f);
        G3D::Vector3 const requested(x, y, z);
        if (z <= INVALID_HEIGHT || std::fabs(z - tank->GetPositionZ()) > FLOOR_TOLERANCE ||
            !IsTribunalHandoffPointSafe(protectors, requested))
            continue;

        PathGenerator path(bot);
        if (!path.CalculatePath(x, y, z) || path.GetPathType() != PATHFIND_NORMAL || path.GetPath().size() < 2)
            continue;
        auto const& candidate = path.GetPath();
        G3D::Vector3 const& end = candidate.back();
        if (tank->GetExactDist2d(end.x, end.y) > FLANK_OFFSET + 1.0f || std::hypot(end.x - x, end.y - y) > 1.0f ||
            !tank->IsWithinLOS(end.x, end.y, end.z) || !IsTribunalHandoffPointSafe(protectors, end))
            continue;

        float const candidateLength = TribunalHandoffPathLength(candidate, gazes, tank->GetPositionZ());
        if (candidateLength < length)
        {
            length = candidateLength;
            points = candidate;
        }
    }
    if (points.empty())
    {
        LOG_DEBUG("playerbots",
                  "tribunal-protector-handoff app_ms={} bot={} protector={} state=no_safe_path pending={}", getMSTime(),
                  bot->GetName(), protectorGuid.GetCounter(), _pendingProtectors.size());
        return true;
    }

    G3D::Vector3 const end = points.back();
    tracePosition("selected", end);
    if (IsDuplicateMove(end.x, end.y, end.z))
        return true;

    // MoveSplinePath recalculates two-point paths.
    if (points.size() == 2)
        points.insert(points.begin() + 1, (points.front() + end) * 0.5f);
    if (bot->IsSitState())
        bot->SetStandState(UNIT_STAND_STATE_STAND);
    uint32 const previousSpline = bot->movespline->GetId();
    bot->GetMotionMaster()->Clear();
    bot->GetMotionMaster()->MoveSplinePath(&points);
    if (bot->movespline->GetId() == previousSpline || bot->movespline->Finalized())
        return true;

    float const delay =
        std::clamp(IN_MILLISECONDS * MoveDelay(length), 0.0f, static_cast<float>(sPlayerbotAIConfig.MaxWaitForMove));
    RecordLastMovement(bot->GetMapId(), end.x, end.y, end.z, delay, priority);
    LOG_DEBUG("playerbots",
              "tribunal-protector-handoff app_ms={} bot={} protector={} tank={} tank_dist={:.2f} "
              "path_length={:.2f} end=({:.2f},{:.2f},{:.2f})",
              getMSTime(), bot->GetName(), protectorGuid.GetCounter(), tank->GetGUID().GetCounter(),
              bot->GetExactDist2d(tank), length, end.x, end.y, end.z);
    return true;
}
