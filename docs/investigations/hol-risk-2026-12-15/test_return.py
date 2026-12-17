"""Compile the actual hold-return branch with a two-member group and simulated movement."""
from pathlib import Path
import subprocess
import sys
import tempfile

src = Path(sys.argv[1]).read_text()
begin = src.index('        bool const heldHere =')
branch = src[begin:src.index('        if (!HoldGroupAt(*item))', begin)]
reset = src.split('void DungeonRunAdvanceAction::ReleaseGroup()', 1)[1].split('_backtracking =',1)[0]
assert '_returningToHold = false;' in reset
test = r"""
#include <cassert>
#include <set>
#define LOG_DEBUG(...) ((void)0)
#define AI_VALUE(type,key) 0
struct Group;
struct Player {
    struct Spline { bool done=false; bool Finalized() {return done;} } motion;
    Spline* movespline=&motion;
    Group* group = nullptr;
    float distance = 24;
    bool combat = false;
    int map = 602;
    Group* GetGroup() { return group; }
    int GetMapId() { return map; }
    float GetExactDist(float,float,float) { return distance; }
    bool IsInCombat() { return combat; }
};
struct GroupReference {
    Player* member;
    GroupReference* link;
    Player* GetSource() { return member; }
    GroupReference* next() { return link; }
};
struct Group {
    GroupReference* first;
    GroupReference* GetFirstMember() { return first; }
};
enum class MovementPriority { MOVEMENT_NORMAL };
struct Item { float holdX=0,holdY=0,holdZ=0; bool stay=true; int awaySpawn=1; };
struct Scenario {
    Player tank, rogue;
    GroupReference tail{&rogue,nullptr}, head{&tank,&tail};
    Group group{&head};
    Player* bot=&tank;
    Item it, *item=&it;
    int index=26, calls=0, walks=0, route[1]={0};
    int _holdX=0,_holdY=0,_holdZ=0;
    float HOLD_ARRIVED=8,GROUP_RANGE=35;
    bool _returningToHold=false,direct=true;
    std::set<int> _held, _pullAttempts{26};
    Scenario() {tank.group=&group;}
    bool duplicate=false, pending=false, stuck=false;
    int checks=0, advances=0;
    bool StuckWithoutProgress(int i, float, Item const& current) {
        assert(i==index && &current==item);
        ++checks;
        return stuck;
    }
    bool IsDuplicateMove(...) {return duplicate;}
    bool IsWaitingForLastMove(...) {return pending;}
    void ReleaseGroup() {_held.clear();_returningToHold=false;}
    bool TraceDue() {return false;}
    bool MoveTo(...) {++walks;return direct;}
    int* MoveToFloorNodeAhead(...) {++advances;return nullptr;}
    bool HoldGroupAt(Item&) {++calls;_held.insert(1);return false;}
    bool step() {
BRANCH
        return false;
    }
};
int main() {
    Scenario a;
    assert(a.step() && a.calls==1 && a._returningToHold);
    assert(a.step() && a.walks==2 && a.calls==1);
    a.tank.distance=8;
    assert(!a.step() && !a._returningToHold);
    a.tank.distance=24;
    assert(!a.step() && a.walks==2);
    Scenario b;
    assert(b.step());
    b.direct=false;
    b.duplicate=true;
    assert(b.step() && b._returningToHold);
    b.duplicate=false;
    b.pending=true;
    assert(b.step() && b._returningToHold);
    b.tank.motion.done=true;
    assert(!b.step() && !b._returningToHold && b._held.empty());
    Scenario waiting;
    waiting.direct=false;
    waiting.pending=true;
    assert(!waiting.step() && waiting.advances==0 && waiting.checks==0);
    waiting.tank.motion.done=true;
    assert(!waiting.step() && waiting.advances==0 && waiting.checks==1);
    waiting.stuck=true;
    assert(!waiting.step() && waiting.advances==1 && waiting.checks==2);
    Scenario c;
    assert(c.step());
    c.direct=false;
    assert(!c.step() && c._held.empty());
    for(int i=0;i<7;++i) {
        Scenario s;
        if(i==0) s.it.stay=false;
        if(i==1) s.it.awaySpawn=0;
        if(i==2) s._pullAttempts.clear();
        if(i==3) s.direct=false;
        if(i==4) s.rogue.map=619;
        if(i==5) s.rogue.distance=36;
        if(i==6) s.rogue.combat=true;
        s.step();
        assert(s.calls==0 && !s._returningToHold);
    }
}
"""
with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp)/'test')
    subprocess.run(['c++','-std=c++17','-Wall','-Wextra','-Werror','-x','c++','-','-o',exe],
                   input=test.replace('BRANCH',branch),text=True,check=True)
    subprocess.run([exe],check=True)
print('Hold return assertions passed')
