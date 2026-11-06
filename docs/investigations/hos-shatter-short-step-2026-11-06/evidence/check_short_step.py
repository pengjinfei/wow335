"""Reuse the endpoint checks and exercise both lengths of the real candidate search."""
from pathlib import Path
import runpy
import subprocess
import tempfile

here = Path(__file__).resolve().parent
prior = here.parents[1] / 'hos-shatter-endpoint-2026-11-06/evidence/check_endpoint.py'
code = runpy.run_path(str(prior))['code'].split('int main() {', 1)[0]
code = code.replace('bool missingEnd=false;', '''
    bool missingEnd=false;
    float center=10, maxDistance=100;
''')
code = code.replace('return missingEnd &&', '''
        if (std::hypot(x-center,y)>maxDistance)
            return INVALID_HEIGHT;
        return missingEnd &&''')
code = code.replace('bool HasAura(int) const { return true; }', '''
    bool slammed=true;
    bool HasAura(int) const { return slammed; }
''')
code = code.replace('searches++;', '''
        searches++;
        points={bot.pos,{x,y,0}};
        if (lowMiddle) points.back()=bot.pos;
        return true;
''')
code += r'''
int main() {
    bot.pos={10,0,0};
    bot.slammed=false;
    boss.pos={0,0,0};
    ally.pos={9,0,0};
    map.ground=0;
    ShatterSpreadAction action;
    assert(action.Execute({}));
    assert(searches==12 && std::abs(action.recorded.x-15)<.001f);

    map.maxDistance=2.51f;
    searches=0;
    assert(action.Execute({}));
    assert(searches==12 && std::abs(action.recorded.x-12.5f)<.001f);
    assert((action.recorded-bot.spline.end).length()<.001f);

    bot.slammed=true;
    bot.pos={35,0,0};
    ally.pos={30,0,0};
    map.center=35;
    assert(action.Execute({}));
    assert(boss.GetExactDist2d(action.recorded.x,action.recorded.y)<35);
    assert(bot.GetExactDist2d(action.recorded.x,action.recorded.y)<=2.51f);
    assert(ally.GetExactDist2d(action.recorded.x,action.recorded.y)>bot.GetExactDist2d(&ally));

    lowMiddle=true;
    assert(!action.Execute({}));
    lowMiddle=false;
    pathType=0x11;
    assert(!action.Execute({}));
    pathType=PATHFIND_NORMAL;
    map.maxDistance=0;
    assert(!action.Execute({}));
    std::puts("PASS: 6 short-step cases covering full-step precedence, preparation fallback, post-slam short arc, unchanged-score projection and path/floor rejection");
}
'''

with tempfile.TemporaryDirectory() as temp:
    source = Path(temp) / 'test.cpp'
    exe = Path(temp) / 'test'
    source.write_text(code)
    subprocess.run(['clang++', '-std=c++20', str(source), '-o', str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
