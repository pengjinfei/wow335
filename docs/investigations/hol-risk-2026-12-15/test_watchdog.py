"""Exercise the exact watchdog body from an applied patch with synthetic frames and map records."""
import subprocess
import sys
import tempfile
from pathlib import Path

src = Path(sys.argv[1]).read_text()
start = src.index('bool DungeonRunAdvanceAction::StuckWithoutProgress(')
method = src[start:src.index('\n}', start) + 2]
test = r"""
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <map>
#include <vector>
#define LOG_DEBUG(...) ((void)0)
using uint32 = uint32_t;
uint32 clockMs;
uint32 getMSTime() { return clockMs; }
uint32 getMSTimeDiff(uint32 a, uint32 b) { return b-a; }
struct Creature { bool alive; bool IsAlive() const { return alive; } };
struct Map {
    std::multimap<uint32, Creature*> creatures;
    auto const& GetCreatureBySpawnIdStore() const { return creatures; }
    Map* GetMap() { return this; }
};
struct DungeonRouteItem {
    bool hold = true, stay = true, repeat = false, boss = false;
    std::vector<uint32> summonEntries, spawnIds = {1,2,3};
};
struct DungeonRunAdvanceAction {
    Map* bot;
    uint32 _stuckItem = UINT32_MAX, _stuckSinceMs = 0, _stuckWindows = 0, _stuckDead = 0;
    float _stuckProgress = 0;
    static constexpr uint32 STUCK_PROGRESS_MS = 90000;
    bool StuckWithoutProgress(uint32,float,DungeonRouteItem const&);
};
METHOD
int main() {
    for (int mode=0; mode<=8; ++mode) {
        Map m;
        Creature first{true}, second{true}, third{true};
        m.creatures = {{1,&first},{2,&second},{3,&third}};
        DungeonRouteItem item;
        if (mode==1) item.stay=false;
        if (mode==2) item.hold=false;
        if (mode==3) item.boss=true;
        if (mode==4) item.repeat=true;
        if (mode==5) item.summonEntries={1};
        if (mode==6) item.spawnIds={1};
        if (mode==7) m.creatures.emplace(1,&third);
        DungeonRunAdvanceAction a{&m};
        auto tick=[&](uint32 t) { clockMs=t; return a.StuckWithoutProgress(29,688,item); };
        assert(!tick(1));
        assert(!tick(90000));
        a._stuckWindows=1;
        first.alive=false;
        if (mode==8) m.creatures.erase(1);
        assert(tick(90001)==(mode!=0));
        assert(a._stuckWindows==1);
        if (mode) continue;
        first.alive=true;
        assert(!tick(150001));
        first.alive=false;
        assert(tick(180001));
        second.alive=false;
        assert(!tick(215001));
        assert(!tick(305000));
        assert(tick(305001));
        assert(!a.StuckWithoutProgress(30,688,item) && !a._stuckWindows);
        clockMs+=90000;
        assert(!a.StuckWithoutProgress(30,690,item));
        clockMs+=90000;
        assert(a.StuckWithoutProgress(30,690,item));
    }
}
"""
with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp) / 'test')
    subprocess.run(['c++','-std=c++17','-Wall','-Wextra','-Werror','-x','c++','-','-o',exe],
                   input=test.replace('METHOD',method),text=True,check=True)
    subprocess.run([exe],check=True)
    print('watchdog assertions passed')
