"""Run the existing C++ action harness with the preparation candidate and priority."""
from pathlib import Path

root = Path.cwd()
prior = root / 'docs/investigations/hos-shatter-reachable-2026-11-06/evidence/check_reachable.py'
module = root / 'azerothcore-wotlk/modules/mod-playerbots'
text = prior.read_text().split('with tempfile.TemporaryDirectory()', 1)[0]
env = {'__file__': str(prior)}
exec(compile(text, str(prior), 'exec'), env)
stubs = env['stubs'].replace('    bool HasAura(int) const { return true; }', '''
    bool slammed=true, shaman=false, healer=false, rangedDps=false;
    bool HasAura(int) const { return slammed; }
    int getClass() const { return shaman ? 7 : 0; }
''')
stubs = stubs.replace('static bool IsHeal(Unit*) { return false; }', '''
    static bool IsHeal(Unit* unit) { return unit->healer; }
    static bool IsRangedDps(Unit* unit) { return unit->rangedDps; }
''')
stubs = stubs.replace('#define AI_VALUE(...) GuidVector({1,2})', '''
constexpr int CLASS_SHAMAN = 7;
Unit* currentTarget = nullptr;
template <typename T> T TestValue();
template <> GuidVector TestValue<GuidVector>() { return {1,2}; }
template <> Unit* TestValue<Unit*>() { return currentTarget; }
#define AI_VALUE(type, ...) TestValue<type>()
''')
stubs = stubs.replace('        if (pathCase) {', '''
        if (pathCase == 3) {
            if (std::abs(x - 8.75f) > .001f || std::abs(y) > .001f)
                return false;
            points = {bot.pos, {x,y,0}};
            if (lowMiddle)
                points.insert(points.begin()+1, {9.5f,0,-2});
            return true;
        }
        if (pathCase) {
''')
trigger = (module / 'src/Ai/Dungeon/HoS/HoSTriggers.cpp').read_text()
handler = trigger[trigger.index('std::vector<NextAction> KrystallusGroundSlamTrigger::getHandlers()'):
                  trigger.index('bool SjonnirLightningRingTrigger::IsActive()')]
priority_stub = '''
constexpr float ACTION_RAID=60, ACTION_NORMAL=10;
struct NextAction { char const* name; float relevance; };
struct KrystallusGroundSlamTrigger { Unit* bot=&::bot; std::vector<NextAction> getHandlers(); };
'''
tests = env['tests'].replace('    std::puts(', '''
    bot.pos = {10,0,0};
    boss.pos = {0,0,0};
    ally.pos = {10.5f,0,0};
    ally.stunned = false;
    ally.spline.active = false;
    bot.slammed = false;
    bot.shaman = true;
    bot.rangedDps = true;
    pathCase = 3;
    KrystallusGroundSlamTrigger trigger;
    assert(trigger.getHandlers()[0].relevance == 56);
    assert(action.Execute({}));
    assert(std::abs(action.recorded.x - 8.75f) < .001f);

    currentTarget = &boss;
    assert(trigger.getHandlers()[0].relevance == 11);
    assert(!action.Execute({}));
    currentTarget = nullptr;
    bot.healer = true;
    assert(trigger.getHandlers()[0].relevance == 11);
    assert(!action.Execute({}));
    bot.healer = false;
    bot.slammed = true;
    assert(trigger.getHandlers()[0].relevance == 65);
    assert(!action.Execute({}));
    bot.slammed = false;
    bot.shaman = false;
    assert(trigger.getHandlers()[0].relevance == 11);
    assert(!action.Execute({}));
    bot.shaman = true;
    bot.rangedDps = false;
    assert(trigger.getHandlers()[0].relevance == 11);
    assert(!action.Execute({}));
    bot.rangedDps = true;
    lowMiddle = true;
    assert(!action.Execute({}));
    lowMiddle = false;
    std::puts("PASS: targetless ranged-shaman priority, short preparation path and guards");
    std::puts(''')
with env['tempfile'].TemporaryDirectory() as work:
    test = Path(work) / 'test.cpp'
    binary = Path(work) / 'test'
    test.write_text(stubs + env['body'] + env['old'] + priority_stub + handler + tests)
    env['subprocess'].run(['clang++', '-std=c++20', str(test), '-o', str(binary)], check=True)
    env['subprocess'].run([str(binary)], check=True)
