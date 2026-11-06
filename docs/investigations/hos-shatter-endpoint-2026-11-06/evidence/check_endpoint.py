"""Exercise the real spread action with deterministic navmesh responses."""
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[4]
ACTION = ROOT / 'azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp'
body = ACTION.read_text().split('bool AvoidLightningRingAction::Execute', 1)[0]
body = body[body.index('bool ShatterSpreadAction::Execute'):]

code = r'''
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <limits>
#include <vector>
using uint32 = unsigned;
using GuidVector = std::vector<int>;
struct Event {};
constexpr int SPELL_GROUND_SLAM=50827, DEBUFF_GROUND_SLAM=50833;
constexpr int PATHFIND_NORMAL=1, UNIT_STATE_NOT_MOVE=1, UNIT_FLAG_DISABLE_MOVE=1;
constexpr int UNIT_STAND_STATE_STAND=0;
constexpr float INVALID_HEIGHT=-200000, IN_MILLISECONDS=1000;
#define LOG_INFO(...) ((void)0)
namespace G3D {
struct Vector3 {
    float x=0,y=0,z=0;
    Vector3 operator+(Vector3 p) const { return {x+p.x,y+p.y,z+p.z}; }
    Vector3 operator-(Vector3 p) const { return {x-p.x,y-p.y,z-p.z}; }
    Vector3 operator*(float k) const { return {x*k,y*k,z*k}; }
    float length() const { return std::hypot(x,y,z); }
};
}
using G3D::Vector3;
namespace Movement { using PointsArray=std::vector<Vector3>; }
struct Spline {
    bool active=false;
    uint32 id=0;
    Vector3 end;
    bool Finalized() const { return !active; }
    uint32 GetId() const { return id; }
    Vector3 FinalDestination() const { return end; }
};
struct Motion {
    Spline* spline;
    Movement::PointsArray launched;
    void Clear() {}
    void MoveSplinePath(Movement::PointsArray* path) {
        assert(path->size()>=3);
        launched=*path;
        spline->active=true;
        spline->id++;
        spline->end=path->back();
    }
};
struct Map {
    float ground=193.34f;
    bool missingEnd=false;
    float GetHeight(int,float x,float y,float,bool,float) {
        return missingEnd && std::hypot(x-981.83f,y-802.97f)<.01f ? INVALID_HEIGHT : ground;
    }
} map;
struct Unit {
    Vector3 pos;
    Unit* victim=nullptr;
    Spline spline;
    Spline* movespline=&spline;
    Motion motion{&spline};
    bool tank=false, stunned=false, casting=false;
    bool HasAura(int) const { return true; }
    bool HasUnitState(int) const { return stunned; }
    bool HasUnitFlag(int) const { return false; }
    bool IsMovementPreventedByCasting() const { return casting; }
    bool GetVehicle() const { return false; }
    bool GetDirectTransport() const { return false; }
    bool IsSitState() const { return false; }
    void SetStandState(int) {}
    float GetExactDist2d(Unit* u) const { return GetExactDist2d(u->pos.x,u->pos.y); }
    float GetExactDist2d(float x,float y) const { return std::hypot(pos.x-x,pos.y-y); }
    float GetPositionX() const { return pos.x; }
    float GetPositionY() const { return pos.y; }
    float GetPositionZ() const { return pos.z; }
    int GetGUID() const { return 1; }
    int GetMapId() const { return 599; }
    int GetPhaseMask() const { return 1; }
    Map* GetMap() { return &map; }
    Unit* GetVictim() const { return victim; }
    Motion* GetMotionMaster() { return &motion; }
};
Unit bot, boss, ally;
struct PlayerbotAI {
    static bool IsTank(Unit* u) { return u->tank; }
    static bool IsRanged(Unit*) { return true; }
    static bool IsHeal(Unit*) { return false; }
    Unit* GetUnit(int g) { return g==1 ? &bot : &ally; }
} ai;
#define AI_VALUE2(...) (&::boss)
#define AI_VALUE(...) GuidVector({1,2})
namespace MovementPriority { constexpr int MOVEMENT_COMBAT=1; }
struct Config { unsigned MaxWaitForMove=3000; } sPlayerbotAIConfig;
Vector3 projected{981.83f,802.97f,195.32f};
int pathType=PATHFIND_NORMAL, searches=0;
bool lowMiddle=false;
struct PathGenerator {
    explicit PathGenerator(Unit*) {}
    Movement::PointsArray points;
    bool CalculatePath(float x,float y,float) {
        searches++;
        if (std::hypot(x-978.78f,y-804.35f)>.02f)
            return false;
        points={bot.pos,projected};
        if (lowMiddle) points.insert(points.begin()+1,{982,805,190});
        return true;
    }
    int GetPathType() const { return pathType; }
    Movement::PointsArray const& GetPath() const { return points; }
};
struct ShatterSpreadAction {
    Unit* bot=&::bot;
    PlayerbotAI* botAI=&ai;
    Vector3 recorded;
    bool duplicate=false, waiting=false;
    bool Execute(Event);
    void UpdateMovementState() {}
    bool IsMovingAllowed() const { return true; }
    bool IsWaitingForLastMove(int) const { return waiting; }
    bool IsDuplicateMove(float,float,float) const { return duplicate; }
    float MoveDelay(float d) const { return d/7.0f; }
    void RecordLastMovement(int,float x,float y,float z,float,int) { recorded={x,y,z}; }
};
''' + body + r'''
int main() {
    bot.pos={983.11f,806.85f,194.22f};
    boss.pos={990.97f,793.55f,201.26f};
    ally.pos={983.0f,802.90f,194.22f};
    assert(ally.GetExactDist2d(978.78f,804.35f)>bot.GetExactDist2d(&ally));
    assert(ally.GetExactDist2d(projected.x,projected.y)<bot.GetExactDist2d(&ally));
    ShatterSpreadAction action;
    assert(!action.Execute({}));

    ally.pos={983.12f,806.86f,194.22f};
    assert(action.Execute({}));
    assert((action.recorded-projected).length()<.001f);
    assert((bot.spline.end-projected).length()<.001f);
    assert((bot.motion.launched[1]-(bot.pos+projected)*.5f).length()<.001f);

    ally.spline.active=true;
    ally.spline.end=projected;
    assert(!action.Execute({}));
    ally.spline.active=false;
    pathType=0x11;
    assert(!action.Execute({}));
    pathType=PATHFIND_NORMAL;
    lowMiddle=true;
    assert(!action.Execute({}));
    lowMiddle=false;
    map.missingEnd=true;
    assert(!action.Execute({}));
    map.missingEnd=false;
    auto previousProjection=projected;
    projected.z=198;
    assert(!action.Execute({}));
    projected={976,806.85f,195.32f};
    assert(!action.Execute({}));
    auto previousBoss=boss.pos;
    boss.pos={1013.7f,804.35f,194.22f};
    projected={978.4f,806.85f,195.32f};
    assert(!action.Execute({}));
    boss.pos=previousBoss;
    projected=previousProjection;
    action.duplicate=true;
    assert(!action.Execute({}));
    action.duplicate=false;
    auto priorSearches=searches;
    bot.stunned=true;
    assert(!action.Execute({}));
    bot.stunned=false;
    bot.casting=true;
    assert(!action.Execute({}));
    bot.casting=false;
    action.waiting=true;
    assert(!action.Execute({}));
    action.waiting=false;
    bot.tank=true;
    assert(!action.Execute({}));
    assert(searches==priorSearches);
    std::puts("PASS: 14 cases, including NORMAL 3.348-yard projection, exact submitted path, peer destination, terrain and movement guards");
}
'''

with tempfile.TemporaryDirectory() as temp:
    source = Path(temp) / 'test.cpp'
    exe = Path(temp) / 'test'
    source.write_text(code)
    subprocess.run(['clang++', '-std=c++20', str(source), '-o', str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
