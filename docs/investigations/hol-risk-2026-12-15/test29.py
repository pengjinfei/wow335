"""Check the actual HoL approach decision with paired Steamragers and a Slag cluster."""
from pathlib import Path
import subprocess,sys,tempfile

s = Path(sys.argv[1]).read_text()
body = s[s.index('float HoLMeleeApproachMultiplier::'):s.index('float HoLThreatMultiplier::')]
code = r"""
#include <cassert>
#define LOG_DEBUG(...) ((void)0)
#include <cmath>
using uint32 = unsigned;
constexpr int NPC_HOL_MOLTEN_SLAG=28585, CLASS_ROGUE=4, SPELL_HOL_FEINT=48659;
#include <string_view>
#include <vector>
constexpr int NPC_HOL_STEAMRAGER=28583;
struct Unit {
    int entry=28583;
    float x=0, hp=30;
    bool aura=false;
    int getClass(){return CLASS_ROGUE;}
    bool HasAura(int){return aura;}
    float GetPositionZ(){return 23.3f;}
    float GetHealthPct(){return hp;}
    float GetExactDist2d(Unit* other){return std::abs(x-other->x);}

    bool alive=true,moving=true,near=false;
    Unit* victim=nullptr;
    std::vector<Unit*> attackers;
    auto const& getAttackers(){return attackers;}
    Unit* GetVictim(){return victim;}
    int GetEntry(){return entry;}
    bool IsAlive(){return alive;}
    bool isMoving(){return moving;}
    bool IsWithinMeleeRange(Unit*){return near;}
};
struct Action { std::string_view name="reach melee"; auto getName(){return name;} };
struct PlayerbotAI {
    static bool IsMelee(Unit*){return true;}
    static bool IsDps(Unit*){return true;}
};
struct HoLMeleeApproachMultiplier {
    Unit* bot;
    Unit* current;
    Unit* main;
    float GetValue(Action*);
};
#define AI_VALUE(type,key) (std::string_view(key)=="current target"?current:main)
""" + body + r"""
int main(){
    Action a;
    Unit rogue, tank, lead, rear;
    HoLMeleeApproachMultiplier m{&rogue,&lead,&tank};
    lead.victim=rear.victim=&tank;
    tank.attackers={&lead};
    assert(m.GetValue(&a)==1);
    tank.attackers.push_back(&rear);
    assert(m.GetValue(&a)==0);
    rear.near=true;
    assert(m.GetValue(&a)==1);
    rear.near=false; rear.moving=false;
    assert(m.GetValue(&a)==1);
    rear.moving=true; rear.victim=&rogue;
    assert(m.GetValue(&a)==1);
    rear.victim=&tank; rear.entry=28585;
    assert(m.GetValue(&a)==1);
    rear.entry=28583; a.name="steam flank";
    assert(m.GetValue(&a)==1);
    a.name="reach melee"; m.bot=&tank;
    assert(m.GetValue(&a)==1);
    m.bot=&rogue;
    lead.entry=rear.entry=28585;
    rogue.x=11.77f;
    assert(m.GetValue(&a)==0);
    rogue.x=6.6f;
    assert(m.GetValue(&a)==1);
    rogue.x=11.77f; rogue.aura=true;
    assert(m.GetValue(&a)==1);
    rogue.aura=false;rear.hp=51;
    assert(m.GetValue(&a)==1);
    rear.hp=10;rogue.attackers={&rear};
    assert(m.GetValue(&a)==1);
    rogue.attackers.clear(); rogue.x=16;
    assert(m.GetValue(&a)==1);
    rogue.x=12;rear.x=3;
    assert(m.GetValue(&a)==1);
}
"""
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'check'
    subprocess.run(['c++','-std=c++20','-x','c++','-','-o',exe],input=code,text=True,check=True)
    subprocess.run([exe],check=True)
print('Steam and Slag approach assertions passed')
