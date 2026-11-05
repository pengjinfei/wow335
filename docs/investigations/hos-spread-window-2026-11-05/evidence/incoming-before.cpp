/*
 * This file is part of the mod-playerbots module for AzerothCore. See AUTHORS file for Copyright
 * information; released under GNU GPL v2 license, redistribute/modify under version 2 of the License,
 * or (at your option) any later version.
 */
// Decision-only reproduction frozen against local eec60cb6.

#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <limits>
#include <vector>
#include <string>
using uint32=unsigned;using GuidVector=std::vector<int>;struct Event{};
constexpr int SPELL_GROUND_SLAM=50827,DEBUFF_GROUND_SLAM=50833;
constexpr float ACTION_RAID=60,ACTION_NORMAL=10;
struct NextAction{std::string name;float relevance;NextAction(std::string n,float r):name(n),relevance(r){}};
constexpr float INVALID_HEIGHT=-200000;
#define LOG_INFO(...) ((void)0)
struct Map{float floor=0;bool onlyOutside=false;float GetHeight(int,float x,float,float,bool,float){return onlyOutside&&x<=55?INVALID_HEIGHT:floor;}} map;
struct Point{float x=0,y=0,z=0;};namespace G3D{using Vector3=Point;}
struct Spline{bool done=true;Point end;bool Finalized()const{return done;}Point FinalDestination()const{return end;}} botSpline,allySpline,bossSpline;
struct Unit{
 int guid;float x,y,z;Unit* victim=nullptr;Spline* movespline=nullptr;bool slammed=true,ranged=true,healer=false,combat=true;
 bool HasAura(int){return slammed;}bool IsInCombat(){return combat;}
 float GetExactDist2d(Unit* u)const{return std::hypot(x-u->x,y-u->y);}
 float GetExactDist2d(float px,float py)const{return std::hypot(x-px,y-py);}
 float GetPositionX()const{return x;}float GetPositionY()const{return y;}float GetPositionZ()const{return z;}
 int GetGUID()const{return guid;}int GetMapId()const{return 599;}int GetPhaseMask()const{return 1;}
 Map* GetMap(){return &map;}Unit* GetVictim(){return victim;}char const* GetName(){return "test";}
};
Unit bot{1,10,0,0},boss{9,0,0,0},ally{2,10.1f,0,0};Unit* bossUnit=&boss;
GuidVector members{1,2};bool unresolved=false;
struct PlayerbotAI{static bool IsRanged(Unit* u){return u->ranged;}static bool IsHeal(Unit* u){return u->healer;}};
struct AI{Unit* GetUnit(int g){return g==1?&bot:g==2&&!unresolved?&ally:nullptr;}} ai;
#define AI_VALUE2(...) bossUnit
#define AI_VALUE(...) ::members
namespace MovementPriority{constexpr int MOVEMENT_COMBAT=1;}
struct Action{
 Unit* bot=&::bot;AI* botAI=&ai;int calls=0;float x=0,y=0,z=0;bool moveResult=true;
 bool MoveTo(int,float px,float py,float pz,bool,bool,bool,bool,int){++calls;x=px;y=py;z=pz;return moveResult;}
};
struct ShatterSpreadAction:Action{bool Execute(Event);};struct OldShatterSpreadAction:Action{bool Execute(Event);};
struct KrystallusGroundSlamTrigger{Unit* bot=&::bot;bool IsActive();std::vector<NextAction> getHandlers();};
bool OldShatterSpreadAction::Execute(Event /*event*/)
{
    Unit* boss = AI_VALUE2(Unit*, "find target", "krystallus");
    if (!boss) { return false; }
    // The tank keeps him where he is; the others spread round them.
    if (boss->GetVictim() == bot)
        return false;

    float radius = 40.0f;
    Unit* closestMember = nullptr;

    GuidVector members = AI_VALUE(GuidVector, "group members");
    for (auto& member : members)
    {
        Unit* unit = botAI->GetUnit(member);
        if (!unit || bot->GetGUID() == member)
        {
            continue;
        }
        if (!closestMember || bot->GetExactDist2d(unit) < bot->GetExactDist2d(closestMember))
        {
            closestMember = unit;
        }
    }

    if (!closestMember || bot->GetExactDist2d(closestMember) >= radius)
        return false;

    // Spread on Krystallus' platform only: stepping away from the nearest member without bounds took bots over its
    // edge, they fell among the Crystalline Shardlings below and died where the group could not reach them (full
    // runs 2333, 2334). Of the points a step away, the one farthest from every member, within reach of the boss and
    // on the bot's own level (no drop). Bound to his level instead, bots standing 30 yd down the slope had no point to
    // go to, stood together and four died to one Shatter (run 2341).
    constexpr float SPREAD_STEP = 5.0f;
    constexpr float SPREAD_BOSS_RANGE = 35.0f;
    constexpr float SPREAD_MAX_DROP = 1.0f;
    constexpr float SPREAD_MAX_CLIMB = 2.0f;
    float bestScore = -1.0f;
    float bestX = 0.0f;
    float bestY = 0.0f;
    for (int i = 0; i < 12; ++i)
    {
        float const angle = i * float(M_PI) / 6.0f;
        float const x = bot->GetPositionX() + SPREAD_STEP * std::cos(angle);
        float const y = bot->GetPositionY() + SPREAD_STEP * std::sin(angle);
        if (boss->GetExactDist2d(x, y) > SPREAD_BOSS_RANGE)
            continue;
        float const ground = bot->GetMap()->GetHeight(bot->GetPhaseMask(), x, y, bot->GetPositionZ() + 2.0f, true, 6.0f);
        // Never lower than where the bot stands: step by step down the slope leads to the Shardlings below. Nor up:
        // climbing the rocks round his room the tank reached ground the collision model lacks and fell from z 221
        // through the map (runs 2334, 2343, 2350).
        if (ground <= INVALID_HEIGHT || ground < std::min(bot->GetPositionZ(), boss->GetPositionZ()) - SPREAD_MAX_DROP ||
            ground > bot->GetPositionZ() + SPREAD_MAX_CLIMB)
            continue;
        float nearest = std::numeric_limits<float>::max();
        for (auto& member : members)
            if (Unit* unit = botAI->GetUnit(member))
                if (unit != bot)
                    nearest = std::min(nearest, unit->GetExactDist2d(x, y));
        if (nearest > bestScore)
        {
            bestScore = nearest;
            bestX = x;
            bestY = y;
        }
    }
    if (bestScore <= bot->GetExactDist2d(closestMember))
        return false;
    return MoveTo(bot->GetMapId(), bestX, bestY, bot->GetPositionZ(), false, false, false, false,
                  MovementPriority::MOVEMENT_COMBAT);
}
bool ShatterSpreadAction::Execute(Event /*event*/)
{
    Unit* boss = AI_VALUE2(Unit*, "find target", "krystallus");
    if (!boss) { return false; }
    // The tank keeps him where he is; the others spread round them.
    if (boss->GetVictim() == bot)
        return false;

    bool const slammed = bot->HasAura(SPELL_GROUND_SLAM) || bot->HasAura(DEBUFF_GROUND_SLAM);
    if (!slammed && !PlayerbotAI::IsRanged(bot) && !PlayerbotAI::IsHeal(bot))
        return false;
    float const radius = slammed ? 40.0f : 20.0f;
    Unit* closestMember = nullptr;

    GuidVector members = AI_VALUE(GuidVector, "group members");
    for (auto& member : members)
    {
        Unit* unit = botAI->GetUnit(member);
        if (!unit || bot->GetGUID() == member)
        {
            continue;
        }
        if (!closestMember || bot->GetExactDist2d(unit) < bot->GetExactDist2d(closestMember))
        {
            closestMember = unit;
        }
    }

    if (!closestMember || bot->GetExactDist2d(closestMember) >= radius)
        return false;

    // Spread on Krystallus' platform only: stepping away from the nearest member without bounds took bots over its
    // edge, they fell among the Crystalline Shardlings below and died where the group could not reach them (full
    // runs 2333, 2334). Of the points a step away, the one farthest from every member, within reach of the boss and
    // on the bot's own level (no drop). Bound to his level instead, bots standing 30 yd down the slope had no point to
    // go to, stood together and four died to one Shatter (run 2341).
    constexpr float SPREAD_STEP = 5.0f;
    constexpr float SPREAD_BOSS_RANGE = 35.0f;
    constexpr float SPREAD_MAX_DROP = 1.0f;
    constexpr float SPREAD_MAX_CLIMB = 2.0f;
    float const bossDistance = bot->GetExactDist2d(boss);
    // A knockback can put us outside the ring; spread without moving any farther from the boss.
    float const bossRange = std::max(SPREAD_BOSS_RANGE, bossDistance);
    uint32 rangeRejected = 0;
    uint32 groundRejected = 0;
    float bestScore = -1.0f;
    float bestX = 0.0f;
    float bestY = 0.0f;
    for (int i = 0; i < 12; ++i)
    {
        float const angle = i * float(M_PI) / 6.0f;
        float const x = bot->GetPositionX() + SPREAD_STEP * std::cos(angle);
        float const y = bot->GetPositionY() + SPREAD_STEP * std::sin(angle);
        if (boss->GetExactDist2d(x, y) > bossRange)
        {
            ++rangeRejected;
            continue;
        }
        float const ground = bot->GetMap()->GetHeight(bot->GetPhaseMask(), x, y, bot->GetPositionZ() + 2.0f, true, 6.0f);
        // Never lower than where the bot stands: step by step down the slope leads to the Shardlings below. Nor up:
        // climbing the rocks round his room the tank reached ground the collision model lacks and fell from z 221
        // through the map (runs 2334, 2343, 2350).
        if (ground <= INVALID_HEIGHT || ground < std::min(bot->GetPositionZ(), boss->GetPositionZ()) - SPREAD_MAX_DROP ||
            ground > bot->GetPositionZ() + SPREAD_MAX_CLIMB)
        {
            ++groundRejected;
            continue;
        }
        float nearest = std::numeric_limits<float>::max();
        for (auto& member : members)
            if (Unit* unit = botAI->GetUnit(member))
                if (unit != bot)
                {
                    nearest = std::min(nearest, unit->GetExactDist2d(x, y));
                    // Do not chase a teammate to the same point while both are still moving.
                    if (!unit->movespline->Finalized())
                    {
                        G3D::Vector3 const destination = unit->movespline->FinalDestination();
                        nearest = std::min(nearest, std::hypot(destination.x - x, destination.y - y));
                    }
                }
        if (nearest > bestScore)
        {
            bestScore = nearest;
            bestX = x;
            bestY = y;
        }
    }
    float const nearest = bot->GetExactDist2d(closestMember);
    bool const moved = bestScore > nearest && MoveTo(bot->GetMapId(), bestX, bestY, bot->GetPositionZ(), false, false,
                                                     false, false, MovementPriority::MOVEMENT_COMBAT);
    LOG_INFO("playerbots",
             "krystallus-spread app_ms={} bot={} pos=({:.2f},{:.2f},{:.2f}) boss_dist={:.2f} "
             "nearest={:.2f} range_rejected={} ground_rejected={} best={:.2f} "
             "dest=({:.2f},{:.2f}) moved={} slammed={} speed={:.2f} can_move={}",
             getMSTime(), bot->GetName(), bot->GetPositionX(), bot->GetPositionY(), bot->GetPositionZ(), bossDistance,
             nearest, rangeRejected, groundRejected, bestScore, bestX, bestY, moved, slammed, bot->GetSpeed(MOVE_RUN),
             botAI->CanMove());
    return moved;
}
bool KrystallusGroundSlamTrigger::IsActive()
{
    Unit* boss = AI_VALUE2(Unit*, "find target", "krystallus");
    if (!boss) { return false; }

    // Check both of these... the spell is applied first, debuff later.
    // Neither is active for the full duration so we need to trigger off both
    return bot->HasAura(SPELL_GROUND_SLAM) || bot->HasAura(DEBUFF_GROUND_SLAM) ||
           (boss->IsInCombat() && boss->GetVictim() != bot && (PlayerbotAI::IsRanged(bot) || PlayerbotAI::IsHeal(bot)));
}
std::vector<NextAction> KrystallusGroundSlamTrigger::getHandlers()
{
    bool const slammed = bot->HasAura(SPELL_GROUND_SLAM) || bot->HasAura(DEBUFF_GROUND_SLAM);
    // Establish spacing before the slowing stacks, without taking priority over normal healing.
    return {NextAction("shatter spread", slammed ? ACTION_RAID + 5 : ACTION_NORMAL + 1)};
}
int main(){
 constexpr bool candidate=true;
 int count=0;
 auto reset=[](){bot={1,10,0,0};ally={2,10.1f,0,0};boss={9,0,0,0};bossUnit=&boss;botSpline={};allySpline={};bossSpline={};bot.movespline=&botSpline;ally.movespline=&allySpline;boss.movespline=&bossSpline;map={};members={1,2};unresolved=false;};
 auto check=[&](bool oldMoves,bool newMoves,bool moveResult=true){
  OldShatterSpreadAction a;ShatterSpreadAction b;a.moveResult=b.moveResult=moveResult;
  assert(a.Execute({})==oldMoves);assert(b.Execute({})==newMoves);
  if(oldMoves==newMoves){assert(a.calls==b.calls);assert(std::fabs(a.x-b.x)<.001f);assert(std::fabs(a.y-b.y)<.001f);assert(a.z==b.z);}
  if(b.calls&&candidate){float limit=std::max(35.0f,bot.GetExactDist2d(&boss));assert(boss.GetExactDist2d(b.x,b.y)<=limit+.001f);assert(b.z==bot.z);}
  ++count;
 };
 reset();check(true,true);
 reset();bot.x=ally.x=55;ally.x+=.1f;check(false,candidate);
 reset();bot.x=ally.x=55;ally.x+=.1f;map.floor=-200000;check(false,false);
 reset();bot.x=ally.x=55;ally.x+=.1f;map.onlyOutside=true;check(false,false);
 reset();bossUnit=nullptr;check(false,false);
 reset();boss.victim=&bot;check(false,false);
 reset();members={1};check(false,false);
 reset();unresolved=true;check(false,false);
 reset();map.floor=-2;check(false,false);
 reset();map.floor=3;check(false,false);
 reset();bot.x=31;ally.x=31.1f;check(true,true);
 reset();bot.x=55;ally.x=95;check(false,false);
 reset();check(false,false,false);
 reset();bot.z=ally.z=-15;map.floor=-15;check(true,true);
 if(candidate){
  reset();ally.x=bot.x;OldShatterSpreadAction oldAction;assert(oldAction.Execute({}));
  allySpline.done=false;allySpline.end={oldAction.x,oldAction.y,oldAction.z};
  ShatterSpreadAction action;assert(action.Execute({}));
  assert(std::hypot(action.x-oldAction.x,action.y-oldAction.y)>.1f);++count;
  reset();allySpline.done=false;allySpline.end={900,900,0};check(true,true);
  reset();allySpline.done=true;allySpline.end={15,0,0};check(true,true);
  reset();botSpline.done=false;botSpline.end={15,0,0};check(true,true);
 }
 reset();bot.slammed=false;bot.ranged=false;ShatterSpreadAction melee;assert(!melee.Execute({}));++count;
 reset();bot.slammed=false;ShatterSpreadAction preparation;assert(preparation.Execute({}));++count;
 reset();bot.slammed=false;bot.ranged=false;bot.healer=true;ShatterSpreadAction healer;assert(healer.Execute({}));++count;
 reset();bot.slammed=false;ally.x=30;ShatterSpreadAction spaced;assert(!spaced.Execute({}));++count;
 reset();bot.slammed=false;ally.x=29.9f;ShatterSpreadAction close;assert(close.Execute({}));++count;
 reset();KrystallusGroundSlamTrigger trigger;assert(trigger.IsActive());assert(trigger.getHandlers()[0].relevance==65);count+=2;
 bot.slammed=false;assert(trigger.IsActive());assert(trigger.getHandlers()[0].name=="shatter spread");assert(trigger.getHandlers()[0].relevance==11);count+=3;
 boss.combat=false;assert(!trigger.IsActive());++count;
 boss.combat=true;boss.victim=&bot;assert(!trigger.IsActive());++count;
 boss.victim=nullptr;bot.ranged=false;assert(!trigger.IsActive());++count;
 bot.healer=true;assert(trigger.IsActive());++count;
 bossUnit=nullptr;assert(!trigger.IsActive());++count;
 reset();ally.x=22.2f;allySpline.done=false;allySpline.end={bot.x,bot.y,bot.z};
 ShatterSpreadAction incoming;bool accepted=incoming.Execute({});
 float current=bot.GetExactDist2d(&ally);float before=std::hypot(allySpline.end.x-bot.x,allySpline.end.y-bot.y);
 float after=std::min(ally.GetExactDist2d(bot.x+5,bot.y),std::hypot(allySpline.end.x-bot.x-5,allySpline.end.y-bot.y));
 assert(current>12 && before==0 && after>4.9f && !accepted && incoming.calls==0);
 std::printf("REPRODUCED: current member distance=%.2f, current score with incoming endpoint=%.2f, valid candidate score=%.2f, actual Execute=%d\n",current,before,after,accepted);
 std::printf("PASS: %d real-action cases; outside-range=%s; pending peer destination separated; floor/victim/move guards preserved\n",count,candidate?"admitted without moving farther from boss":"unchanged telemetry");
}
