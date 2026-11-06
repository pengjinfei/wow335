"""Run the live C++ spread scorer against archived geometry and synthetic paths."""
from pathlib import Path
import subprocess
import tempfile

here = Path(__file__).resolve().parent
prior = here.parents[1] / 'hos-shatter-endpoint-2026-11-06/evidence/check_endpoint.py'
source = here.parents[3] / 'azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp'
cpp = source.read_text()
body = cpp[cpp.index('namespace\n{'):cpp.index('bool AvoidLightningRingAction::Execute')]
stubs, endpoint_tests = prior.read_text().split("code = r'''", 1)[1].split("''' + body + r'''", 1)
stubs = stubs.replace('using uint32 = unsigned;', 'using uint32 = unsigned;\nusing int32 = int;')
stubs = stubs.replace('struct Event {};', '''
struct Event {};
constexpr int EFFECT_0=0, MOVE_RUN=1;
struct Aura { int stacks=0; int GetStackAmount() const { return stacks; } };
struct AuraEffect {
    int next=0, period=1000;
    int GetAmplitude() const { return period; }
    int GetPeriodicTimer() const { return next; }
};
''')
stubs = stubs.replace('float length() const', 'bool operator==(Vector3 const&) const = default;\n    float length() const')
stubs = stubs.replace('    bool active=false;', '''
    bool active=false, onTransport=false;
    float velocity=3.02f;
    int advance=0;
    Vector3 start;
    bool isCyclic() const { return false; }
    float Velocity() const { return velocity; }
    int timeElapsed() const { return 2000; }
    void updateState(int ms) { advance=ms; }
    Vector3 ComputePosition() const { return start+(end-start)*(advance/2000.0f); }
''')
stubs = stubs.replace('struct Motion {', 'namespace Movement { using MoveSpline=Spline; }\nstruct Motion {')
stubs = stubs.replace('    bool HasAura(int)', '''
    bool timed=false;
    float speed=3.02f;
    AuraEffect effect;
    Aura grip;
    AuraEffect const* GetAuraEffect(int,int) const { return timed ? &effect : nullptr; }
    Aura const* GetAura(int) const { return timed ? &grip : nullptr; }
    float GetSpeed(int) const { return speed; }
    bool HasAura(int)''')
stubs = stubs.replace('bool lowMiddle=false;', 'bool lowMiddle=false;\nint pathCase=0;')
stubs = stubs.replace('        searches++;', '''
        searches++;
        if (pathCase) {
            if (std::abs(y)>.001f || (std::abs(x-15)>.001f && std::abs(x-12.5f)>.001f))
                return false;
            if (pathCase==2 && x<14)
                return false;
            points={bot.pos,{x,y,0}};
            if (pathCase==1 && x>14)
                points.insert(points.begin()+1,{9,0,0});
            return true;
        }
''')
old = endpoint_tests.split("'''", 1)[0].replace('int main()', 'void TestEndpoint()')
tests = r'''
int main() {
    TestEndpoint();
    PetrificationWindow const mage{107,1000,3};
    assert(mage.TimeLeft()==1107);
    float const budget=mage.Distance(3.02f,mage.TimeLeft());
    assert(std::abs(budget-1.83314f)<.001f);
    assert(std::abs(mage.Distance(3.02f,50)-.151f)<.001f);
    assert(std::abs(PetrificationWindow{961,1000,4}.Distance(1.51f,1107)-1.45111f)<.001f);
    assert((PetrificationWindow{0,1000,5}.Distance(3.02f,1000)==0));

    Vector3 const healer{979.21f,794.78f,197.16f}, middle{983.15f,794.08f,198.35f};
    Vector3 const end{980.46f,792.61f,198.08f}, oldMage{987.79f,798.69f,198.14f};
    auto const first=ReachableSpreadPoint({healer,middle,end},healer,budget);
    assert(std::abs((first-healer).length()-budget)<.001f);
    assert(std::hypot(first.x-oldMage.x,first.y-oldMage.y)<std::hypot(healer.x-oldMage.x,healer.y-oldMage.y));
    assert(ReachableSpreadPoint({healer,middle,end},healer,7.4f)==end);
    assert(ReachableSpreadPoint({healer,healer,end},healer,0)==healer);

    bot.tank=false;
    bot.pos={10,0,0};
    boss.pos={0,0,0};
    ally.pos={9.5f,0,0};
    map.ground=0;
    bot.timed=true;
    bot.effect.next=107;
    bot.grip.stacks=3;
    ShatterSpreadAction action;
    pathCase=1;
    assert(action.Execute({}));
    assert(std::abs(action.recorded.x-12.5f)<.001f);
    assert(action.recorded==bot.spline.end);
    pathCase=2;
    assert(action.Execute({}));
    assert(std::abs(action.recorded.x-15.0f)<.001f);
    bot.grip.stacks=5;
    assert(!action.Execute({}));
    bot.timed=false;
    pathCase=1;
    assert(action.Execute({}));
    assert(std::abs(action.recorded.x-15.0f)<.001f);

    ally.timed=true;
    ally.grip.stacks=4;
    ally.effect.next=961;
    ally.speed=1.51f;
    ally.spline.active=true;
    ally.spline.start=ally.pos;
    ally.spline.end={15.54f,0,0};
    assert(std::abs(SpreadPeerPosition(&ally,1107).x-10.951f)<.01f);
    assert(ally.spline.advance==0);
    ally.stunned=true;
    assert(SpreadPeerPosition(&ally,1107)==ally.pos);
    std::puts("PASS: timed budget and spline forecast, archived detour, reachable ranking, partial move, zero budget and untimed fallback");
}
'''
with tempfile.TemporaryDirectory() as temp:
    test = Path(temp) / 'test.cpp'
    binary = Path(temp) / 'test'
    test.write_text(stubs + body + old + tests)
    subprocess.run(['clang++', '-std=c++20', str(test), '-o', str(binary)], check=True)
    subprocess.run([str(binary)], check=True)
