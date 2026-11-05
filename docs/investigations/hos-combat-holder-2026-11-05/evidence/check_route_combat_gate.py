"""Compile both real route gates against the captured raw/visible attacker split."""
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[4]
MODULE = ROOT / 'azerothcore-wotlk/modules/mod-playerbots'


def body(source, signature):
    start = source.index(signature)
    opening = source.index('{', start)
    depth = 0
    for end in range(opening, len(source)):
        depth += (source[end] == '{') - (source[end] == '}')
        if depth == 0:
            return source[start:end + 1]
    raise AssertionError('Unclosed function')


functions = {}
for label, path, signature in [
    ('trigger', 'src/Ai/Base/Trigger/DungeonRunTriggers.cpp', 'bool DungeonRunTrigger::IsActive()'),
    ('action', 'src/Ai/Base/Actions/DungeonRunActions.cpp', 'bool DungeonRunAdvanceAction::isUseful()'),
]:
    current = (MODULE / path).read_text()
    old = subprocess.check_output(['git', '-C', str(MODULE), 'show', '46c6c853:' + path], text=True)
    functions[label] = body(current, signature)
    functions['old_' + label] = body(old, signature).replace('DungeonRun', 'OldDungeonRun')

code = r'''
#include <cassert>
#include <iostream>
#include <string>
#include <type_traits>
#include <vector>
using GuidVector = std::vector<int>;
GuidVector selected;
template<class T> T value(char const*) {
    if constexpr (std::is_same_v<T, GuidVector>) return selected;
    else return 0;
}
#define AI_VALUE(type, key) value<type>(key)
template<class T> T& refValue(char const*) { static_assert(std::is_same_v<T, GuidVector>); return selected; }
#define AI_VALUE_REF(type, key) refValue<type>(key)
struct Bot {
    bool alive = true, combat = true;
    std::vector<int> raw{1};
    bool IsAlive() const { return alive; }
    bool IsInCombat() const { return combat; }
    auto const& getAttackers() const { return raw; }
    int GetMapId() const { return 599; }
};
struct DungeonRoutePass {};
bool hasRoute = true, hasPass = false, onlyPass = false;
struct DungeonRoute {
    DungeonRoutePass pass;
    DungeonRoutePass const* PassAt(float) const { return hasPass ? &pass : nullptr; }
};
struct DungeonRouteMgr {
    DungeonRoute route;
    static DungeonRouteMgr& instance() { static DungeonRouteMgr mgr; return mgr; }
    DungeonRoute const* Get(int) const { return hasRoute ? &route : nullptr; }
};
bool OnlyPassAttackers(DungeonRoutePass const&, Bot*) { return onlyPass; }
struct Gate {
    Bot* bot;
    bool _backtracking = false;
    unsigned _backtrackWaitSinceMs = 0;
    unsigned releases = 0;
    void ReleaseGroup() { ++releases; }
};
struct DungeonRunTrigger : Gate { bool IsActive(); };
struct OldDungeonRunTrigger : Gate { bool IsActive(); };
struct DungeonRunAdvanceAction : Gate { bool isUseful(); };
struct OldDungeonRunAdvanceAction : Gate { bool isUseful(); };
TRIGGER
OLD_TRIGGER
ACTION
OLD_ACTION
int main() {
    Bot bot;
    DungeonRunTrigger trigger{{&bot}};
    OldDungeonRunTrigger oldTrigger{{&bot}};
    DungeonRunAdvanceAction action{{&bot}};
    OldDungeonRunAdvanceAction oldAction{{&bot}};
    // Captured: combat flag true, raw holder present, all selectable attackers excluded by LOS.
    assert(!oldTrigger.IsActive() && !oldAction.isUseful());
    assert(trigger.IsActive() && action.isUseful());
    selected = {1};
    assert(!trigger.IsActive() && !action.isUseful());
    assert(!oldTrigger.IsActive() && !oldAction.isUseful());
    bot.combat = false;
    assert(trigger.IsActive() && oldTrigger.IsActive());
    assert(action.isUseful() && oldAction.isUseful());
    bot.combat = true; bot.raw.clear();
    // A stale nonempty cache conservatively delays the route until its next refresh.
    assert(oldTrigger.IsActive() && oldAction.isUseful());
    assert(!trigger.IsActive() && !action.isUseful());
    selected.clear();
    assert(trigger.IsActive() && oldTrigger.IsActive());
    assert(action.isUseful() && oldAction.isUseful());
    bot.alive = false;
    assert(!action.isUseful() && !oldAction.isUseful());
    bot.alive = true; hasRoute = false;
    assert(!trigger.IsActive() && !oldTrigger.IsActive());
    assert(!action.isUseful() && !oldAction.isUseful());
    hasRoute = true; bot.raw = {1}; selected = {1}; hasPass = true; onlyPass = true;
    assert(trigger.IsActive() && oldTrigger.IsActive());
    assert(!action.isUseful() && !oldAction.isUseful());
    onlyPass = false;
    assert(!trigger.IsActive() && !oldTrigger.IsActive());
    action._backtracking = oldAction._backtracking = true;
    action.isUseful(); oldAction.isUseful();
    assert(action.releases == 1 && oldAction.releases == 1);
    bot.alive = false; bot.combat = false;
    action.isUseful(); oldAction.isUseful();
    assert(action.releases == 2 && oldAction.releases == 2);
    std::cout << "PASS: both captured LOS gates old=false/new=true; visible combat, no route, death, pass and group release preserved\n";
}
'''
for key in ['old_trigger', 'old_action', 'trigger', 'action']:
    code = code.replace(key.upper(), functions[key])
with tempfile.TemporaryDirectory(prefix='wow335-route-gate-') as directory:
    cpp = Path(directory) / 'check.cpp'
    binary = Path(directory) / 'check'
    cpp.write_text(code)
    env = os.environ.copy()
    env['SDKROOT'] = '/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk'
    subprocess.run(['clang++', '-std=c++20', '-O2', str(cpp), '-o', str(binary)], check=True, env=env)
    subprocess.run([str(binary)], check=True, timeout=5)
