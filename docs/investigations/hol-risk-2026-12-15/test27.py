"""Check the actual HoL approach decision with two Steamragers and varying aggro."""
from pathlib import Path
import subprocess,sys,tempfile

s = Path(sys.argv[1]).read_text()
body = s[s.index('float SteamApproachMultiplier::'):s.index('float HoLThreatMultiplier::')]
code = r"""
#include <cassert>
#include <string_view>
#include <vector>
constexpr int NPC_HOL_STEAMRAGER=28583;
struct Unit {
    int entry=28583;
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
struct SteamApproachMultiplier {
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
    SteamApproachMultiplier m{&rogue,&lead,&tank};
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
}
"""
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'check'
    subprocess.run(['c++','-std=c++20','-x','c++','-','-o',exe],input=code,text=True,check=True)
    subprocess.run([exe],check=True)
print('Steam approach assertions passed')
