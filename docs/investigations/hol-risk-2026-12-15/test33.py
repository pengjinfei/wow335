"""Test the live steam geometry and multiplier against the historical 579/655 failures."""
from pathlib import Path
import subprocess, sys, tempfile

folder = Path(sys.argv[1]) / 'src/Ai/Dungeon/HoL'
s = (folder/'HoLTriggers.cpp').read_text()
cone = s[s.index('bool SteamExposed('):s.index('bool SteamFlankTrigger::')]
s = (folder/'HoLMultipliers.cpp').read_text()
mult = s[s.index('float HoLMeleeApproachMultiplier::'):s.index('float HoLThreatMultiplier::')]
base = Path(__file__).with_name('test29.py').read_text().split('code = r"""')[1].split('"""\nwith tempfile')[0]
base = base.replace('""" + body + r"""', mult)
base = base.replace('struct Unit {', r'''
constexpr float ACTION_MEDIUM_HEAL=20, ACTION_MOVE=30;
struct Unit {
    bool heal=false,ranged=false,los=true;
    float GetExactDist(Unit* other){return GetExactDist2d(other);}
    bool IsInMap(Unit*){return true;}
    bool IsWithinLOSInMap(Unit* other){return other->los;}
''').replace('struct PlayerbotAI {','''struct PlayerbotAI {
    static bool IsRanged(Unit* u){return u->ranged;}
    static bool IsHeal(Unit* u){return u->heal;}''')
base = base.replace('tank.attackers={&lead};','''tank.attackers={&lead};
    rogue.heal=true;
    a.name="follow";assert(m.GetValue(&a)==0);
    tank.los=false;assert(m.GetValue(&a)==1);tank.los=true;
    tank.x=26;assert(m.GetValue(&a)==1);tank.x=0;
    a.name="steam flank";assert(m.GetValue(&a)*38 < ACTION_MEDIUM_HEAL);
    rogue.heal=false;rogue.ranged=true;
    a.name="follow";assert(m.GetValue(&a)==0);
    lead.los=false;assert(m.GetValue(&a)==1);lead.los=true;
    lead.victim=&rogue;assert(m.GetValue(&a)==1);lead.victim=&tank;
    rogue.ranged=false;
    a.name="reach melee";''')
geom = r'''
#include <cmath>
#include <cassert>
#include <algorithm>
constexpr int MOVE_RUN = 1;
struct Position {
    float x=0,y=0,z=0,o=0;
    float GetExactDist2d(Position const* p) const {return std::hypot(x-p->x,y-p->y);}
    float GetAngle(Position const* p) const {return std::atan2(p->y-y,p->x-x);}
    bool HasInArc(float a,Position const* p) const {return std::abs(std::remainder(GetAngle(p)-o,2*M_PI))<=a/2;}
};
struct Unit: Position {
    Position GetPosition() const {return *this;}
    float GetPositionX() const {return x;}
    float GetPositionY() const {return y;}
    float GetPositionZ() const {return z;}
    Unit* victim=nullptr;
    Unit* GetVictim() const {return victim;}
    float GetSpeed(int) const {return 7;}
    bool isMoving() const {return victim;}
    bool IsWithinMeleeRange(Unit const* p) const {return GetExactDist2d(p)<=5;}
};
''' + cone + r'''
int main(){
    Unit a{{1340.76f,-230.91f,0,1.66f}}, b{{1341.33f,-230.60f,0,1.92f}};
    Position hold{1339,-212.4f}, priest{1339.65f,-219.15f}, caster{1339.36f,-216.16f};
    for (auto u:{&a,&b}) {
        assert(!SteamExposed(u,&hold,true));
        assert(SteamExposed(u,&priest,true) && SteamExposed(u,&caster,true));
    }
    Unit incoming, tank{{21,0}};
    Position rogue{17,0}, side{10,8}, touch{-1,0};
    assert(!SteamExposed(&incoming,&rogue,false));
    incoming.victim=&tank;
    assert(SteamExposed(&incoming,&rogue,false));
    assert(!SteamExposed(&incoming,&side,true));
    assert(SteamExposed(&incoming,&touch,false));
}
'''
with tempfile.TemporaryDirectory() as tmp:
    for code in (geom,base):
        exe=Path(tmp)/'check'
        subprocess.run(['c++','-std=c++20','-x','c++','-','-o',exe],input=code,text=True,check=True)
        subprocess.run([exe],check=True)
print('579, moving cone, follow, healing and prior melee assertions passed')
