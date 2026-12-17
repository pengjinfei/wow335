"""Compile the active steam predicates and approach multiplier with sampled positions."""
from pathlib import Path
import subprocess,sys,tempfile
folder=Path(sys.argv[1])/'src/Ai/Dungeon/HoL'
src=(folder/'HoLTriggers.cpp').read_text()
geom=src[src.index("bool SteamThreat("):src.index("bool SteamFlankTrigger::")]
src=(folder/'HoLMultipliers.cpp').read_text()
mult=src[src.index('float HoLMeleeApproachMultiplier::'):src.index('float HoLThreatMultiplier::')]
src=(folder/'HoLActions.cpp').read_text()
assert 'bot->IsNonMeleeSpellCast(false, false, true)' in src
code=r'''
#include <algorithm>
#include <cassert>
#include <cmath>
#include <string_view>
#include <vector>
#define LOG_DEBUG(...) ((void)0)
using uint32=unsigned;
constexpr int NPC_HOL_STEAMRAGER=28583, NPC_HOL_FIRESTORM=28584, NPC_HOL_MOLTEN_SLAG=28585,
              CLASS_ROGUE=4, SPELL_HOL_FEINT=48659;
constexpr float ACTION_MEDIUM_HEAL=20, ACTION_MOVE=30;
struct Position {
    float x=0,y=0,z=0,o=0;
    float GetPositionX() const {return x;}
    float GetPositionY() const {return y;}
    float GetPositionZ() const {return z;}
    float GetExactDist2d(Position const* p) const {return std::hypot(x-p->x,y-p->y);}
    float GetExactDist(Position const* p) const {return GetExactDist2d(p);}
    float GetAngle(Position const* p) const {return std::atan2(p->y-y,p->x-x);}
    bool HasInArc(float a,Position const* p) const {return std::abs(std::remainder(GetAngle(p)-o,2*M_PI))<=a/2;}
};
struct Unit:Position {
    bool heal=false,ranged=false,los=true,moving=false;
    int entry=28583;
    Unit* victim=nullptr;
    std::vector<Unit*> attackers;
    auto const& getAttackers(){return attackers;}
    int getClass() const {return CLASS_ROGUE;}
    bool HasAura(int) const {return false;}
    float GetHealthPct() const {return 30;}
    Unit* GetVictim() const {return victim;}
    int GetEntry() const {return entry;}
    bool IsAlive() const {return true;}
    bool IsInCombat() const {return victim;}
    bool IsInMap(Unit*) const {return true;}
    bool IsWithinLOSInMap(Unit const* other) const {return other->los;}
    bool isMoving() const {return moving;}
    bool IsWithinMeleeRange(Unit const* p) const {return GetExactDist2d(p)<=5;}
};
using ObjectGuid=Unit*;
using GuidVector=std::vector<ObjectGuid>;
struct Action {std::string_view name;auto getName(){return name;}};
struct PlayerbotAI {
    static bool IsRanged(Unit* u){return u->ranged;}
    static bool IsHeal(Unit* u){return u->heal;}
    static bool IsMelee(Unit* u){return !u->ranged;}
    static bool IsDps(Unit* u){return !u->heal;}
    Unit* GetUnit(Unit* u){return u;}
};
struct HoLMeleeApproachMultiplier {
    Unit *bot,*current,*main;
    GuidVector possible;
    PlayerbotAI ai,*botAI=&ai;
    float GetValue(Action*);
    Unit* value(Unit*,std::string_view k){return k=="current target"?current:main;}
    GuidVector value(GuidVector,std::string_view){return possible;}
};
#define AI_VALUE(type,key) value(static_cast<type>(0),key)
'''+geom+mult+r'''
int main(){
    Unit tank{{1351.9f,-195.3f}}, rogue{{1353.5f,-199.7f}}, priest{{1357.2f,-193.f}};
    Unit patrol{{1325.7f,-184.6f,0,-0.63f}}, fire{{1352,-196.8f}};
    fire.victim=&tank;fire.entry=28584;priest.heal=true;
    Action chase{"reach melee"}, follow{"follow"}, flank{"steam flank"};
    HoLMeleeApproachMultiplier m{&rogue,&fire,&tank,{&patrol}};
    assert(!SteamThreat(&patrol,&tank));
    patrol.moving=true;
    assert(SteamThreat(&patrol,&tank));
    assert(SteamExposed(&patrol,&rogue,false,&tank));
    assert(SteamExposed(&patrol,&priest,true,&tank));
    Position side{1360, -186.6f};
    assert(!SteamExposed(&patrol,&side,true,&tank));
    assert(m.GetValue(&chase)==0);
    patrol.o+=M_PI;assert(!SteamThreat(&patrol,&tank));
    assert(m.GetValue(&chase)==1);
    patrol.o-=M_PI;tank.los=false;assert(!SteamThreat(&patrol,&tank));
    tank.los=true;patrol.victim=&tank;tank.attackers={&patrol};
    assert(m.GetValue(&chase)==0);
    patrol.moving=false;assert(m.GetValue(&chase)==1);
    patrol.moving=true;patrol.victim=&priest;assert(m.GetValue(&chase)==1);
    patrol.victim=&tank;
    m.current=&patrol;assert(m.GetValue(&chase)==0);
    patrol.x=tank.x-2;patrol.y=tank.y;assert(m.GetValue(&chase)==1);
    m.bot=&priest;assert(m.GetValue(&follow)==0);
    tank.los=false;assert(m.GetValue(&follow)==1);
    assert(m.GetValue(&flank)*38<ACTION_MEDIUM_HEAL);
    Unit a{{1340.76f,-230.91f,0,1.66f}}, b{{1341.33f,-230.60f,0,1.92f}};
    Position hold{1339,-212.4f}, healer{1339.65f,-219.15f}, caster{1339.36f,-216.16f};
    for(auto u:{&a,&b}){
        u->victim=&tank;
        assert(!SteamExposed(u,&hold,true,&tank));
        assert(SteamExposed(u,&healer,true,&tank) && SteamExposed(u,&caster,true,&tank));
    }
    // Compare against densely sampled moving cones, including near-contact and both sides.
    Unit actor,goal{{22,0}};actor.victim=&goal;actor.moving=true;
    for (int i=-6;i<80;i++) for(int j=-22;j<=22;j++){
        Position p{i*.5f+.037f,j*.5f+.009f};
        bool hit=false;
        for(int k=0;k<=4000;k++){
            Position origin{k*.005f,0};
            float d=origin.GetExactDist2d(&p);
            hit=hit || d<=2 || (d<=15 && origin.HasInArc(53*M_PI/180,&p));
        }
        assert(!hit || SteamExposed(&actor,&p,false,&goal));
    }
}
'''
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'check'
    subprocess.run(['c++','-std=c++20','-O1','-x','c++','-','-o',exe],input=code,text=True,check=True)
    subprocess.run([exe],check=True)
print("Firestorm chase, 579, approaching patrol, LOS, chase, healing and 3870 swept-cone checks passed")
