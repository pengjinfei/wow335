"""Synthetic checks of the HoL trigger and safe-step ordering, compiled from actual bodies."""
import subprocess
import sys
import tempfile
from pathlib import Path

folder = Path(sys.argv[1])
s = (folder / 'HoLTriggers.cpp').read_text()
a = (folder / 'HoLActions.cpp').read_text()
body = s[s.index('bool SlagBurstTrigger::IsActive()'):s.index('bool VolkhanTrigger::IsActive()')]
order = a[a.index('    auto const safer ='):a.index('    leashed.insert(')]
test = r"""
#include <algorithm>
#include <cassert>
#include <string_view>
#include <vector>
using ObjectGuid = int;
using uint32 = unsigned;
using GuidVector = std::vector<int>;
constexpr int NPC_HOL_MOLTEN_SLAG = 28585, SPELL_HOL_FEINT = 48659, CLASS_ROGUE = 4;
struct Unit {
    int id=28585, cls=4;
    bool known=true, near=true, alive=true;
    float hp=50, distance=12;
    Unit* victim=nullptr;
    bool HasSpell(int) { return known; }
    int getClass() { return cls; }
    bool IsInCombat() { return true; }
    bool IsWithinMeleeRange(Unit*) { return near; }
    int GetEntry() { return id; }
    bool IsAlive() { return alive; }
    float GetHealthPct() { return hp; }
    Unit* GetVictim() { return victim; }
    float GetExactDist(Unit* u) { return u->distance; }
};
Unit t, u[2], rogue;
struct AI { Unit* GetUnit(int i) {return &u[i];} } ai;
template<class T> T value(std::string_view key) {
    if constexpr (std::is_same_v<T,GuidVector>) return {0,1};
    else return key=="main tank" ? &t : &u[0];
}
#define AI_VALUE(T,K) value<T>(K)
struct SlagBurstTrigger { Unit* bot=&rogue; AI* botAI=&ai; bool IsActive(); };
""" + body + r"""
struct Candidate {float score,leash,spacing;};
Candidate pick(std::vector<Candidate> leashed, bool outside=false) {
    static constexpr float SPARK_KEEP_AWAY=14;
    std::vector<Candidate> free;
""" + order + r"""
    return leashed.front();
}
int main() {
    SlagBurstTrigger trigger;
    u[0].victim=u[1].victim=&t; assert(trigger.IsActive());
    rogue.cls=8; assert(!trigger.IsActive()); rogue.cls=4;
    rogue.known=false; assert(!trigger.IsActive()); rogue.known=true;
    rogue.near=false; assert(!trigger.IsActive()); rogue.near=true;
    u[1].distance=12.1; assert(!trigger.IsActive()); u[1].distance=11;
    u[1].hp=51; assert(!trigger.IsActive()); u[1].hp=45;
    u[1].victim=&rogue; assert(!trigger.IsActive()); u[1].victim=&t;
    u[1].alive=false; assert(!trigger.IsActive()); u[1].alive=true;
    u[1].id=28584; assert(!trigger.IsActive());
    assert(pick({{14,18,6},{14,20,12}}).spacing==12);
    assert(pick({{13,18,13},{14,20,6}}).score==14);
    assert(pick({{14,18,6},{14,20,12}},true).leash==18);
    assert(pick({{14,18,14},{18,20,14}}).leash==18);
}
"""
if 'a.isolated' in order:
    test = test.replace('float score,leash,spacing;', 'float score,leash; bool isolated;')
    test = test[:test.index('    assert(pick(')] + """
    assert(pick({{14,18,false},{14,20,false}}).leash==18);
    assert(pick({{14,18,false},{14,20,true}}).isolated);
    assert(pick({{13,18,true},{14,20,false}}).score==14);
    assert(pick({{14,18,false},{14,20,true}},true).leash==18);
}
"""
if 'a.coverage' in order:
    test = test.replace('bool isolated;', 'bool isolated; int coverage=0;')
    test = test[:test.rindex('}')] + """
    assert(pick({{21,25,true,0},{17,29,false,1}}).leash==29);
    assert(pick({{21,25,true,0},{17,29,false,1}},true).leash==29);
    assert(pick({{16,18,true,2},{15,20,false,3}}).coverage==3);
    assert(pick({{14,25,false,1},{14,30,true,1}}).isolated);
}
"""
if 'a.inSight' in order:
    test = test.replace('bool isolated;', 'bool isolated; bool inSight=false;')
    test = test[:test.rindex('}')] + """
    assert(pick({{21,25,false,false},{17,29,false,true}}).leash==29);
    assert(pick({{21,25,true,false},{17,29,false,true}}).isolated);
    assert(pick({{21,25,false,false},{17,29,false,true}},true).leash==25);
    assert(pick({{14,25,false,true},{18,29,false,true}}).leash==25);
}
"""
if 'std::sort(leashed.begin(), leashed.end(), safer)' in order:
    test = test[:test.rindex('}')] + """
    assert(pick({{10.2f,38,false},{14,41,false}},true).score==14);
    assert(pick({{10,38,true},{12,41,false}},true).score==12);
    assert(pick({{15,38,false},{19,41,true}},true).leash==38);
}
"""
with tempfile.TemporaryDirectory() as d:
    exe = Path(d) / 'test'
    subprocess.run(['c++','-std=c++20','-x','c++','-','-o',str(exe)],input=test,text=True,check=True)
    subprocess.run([exe],check=True)
print("Slag and Spark assertions passed")
