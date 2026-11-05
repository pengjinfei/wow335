"""Compile real old/new Execute bodies; terrain in this small geometry check is a fake plane."""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
prior = ROOT / 'docs/investigations/hos-spread-window-2026-11-05/evidence/check_window.py'
sys.argv.append('--corrections')
scope = {'__file__': str(prior), '__name__': 'harness'}
exec(prior.read_text().split('with tempfile.TemporaryDirectory')[0], scope)
pinned = scope['method'](subprocess.check_output(
    ['git', '-C', str(scope['MODULE']), 'show', 'f5822ae5:' + scope['PATH']], text=True))
pinned = pinned.replace('ShatterSpreadAction::', 'BeforeArcAction::')
code = scope['code'].replace('int main(){',
    'struct BeforeArcAction:Action{bool Execute(Event);};\n' + pinned + '\nint main(){', 1)
code = code.replace('struct AI{', 'Unit peer3{3,0,0,0},peer4{4,0,0,0},peer5{5,0,0,0};\nstruct AI{', 1)
code = code.replace('g==2&&!unresolved?&ally:nullptr',
                    'g==2&&!unresolved?&ally:g==3?&peer3:g==4?&peer4:g==5?&peer5:nullptr', 1)
checks = r'''
 reset();bot.x=932.61f;bot.y=791.41f;bot.z=195.23f;map.floor=bot.z;
 boss.x=963.18042f;boss.y=771.83380f;boss.z=200.f;
 ally.x=942.57f;ally.y=781.92f;
 peer3={3,996.80f,771.15f,205.15f};peer4={4,969.08f,757.18f,203.62f};peer5={5,984.71f,796.46f,198.07f};
 peer3.movespline=&bossSpline;peer4.movespline=&bossSpline;peer5.movespline=&bossSpline;members={1,2,3,4,5};
 BeforeArcAction stuck;ShatterSpreadAction arc;assert(!stuck.Execute({}));assert(arc.Execute({}));
 assert(boss.GetExactDist2d(arc.x,arc.y)<=bot.GetExactDist2d(&boss));
 assert(ally.GetExactDist2d(arc.x,arc.y)>15.f);assert(std::hypot(arc.x-bot.x,arc.y-bot.y)<=5.001f);++count;
 map.floor=INVALID_HEIGHT;ShatterSpreadAction missingFloor;assert(!missingFloor.Execute({}));++count;
 map.floor=bot.z+3;ShatterSpreadAction highFloor;assert(!highFloor.Execute({}));++count;
 int arcPreserved=0,arcAdded=0,arcStates=0;
 for(float radius:{35.f,36.3f,55.f})for(float tankRadius:{10.f,20.f,30.f})for(int angle=0;angle<360;angle+=30){
  reset();float a=angle*float(M_PI)/180.f;bot.x=radius*std::cos(a);bot.y=radius*std::sin(a);
  ally.x=tankRadius*std::cos(a);ally.y=tankRadius*std::sin(a);
  BeforeArcAction oldAction;ShatterSpreadAction newAction;bool oldMoved=oldAction.Execute({});bool newMoved=newAction.Execute({});
  if(oldMoved){assert(newMoved);assert(std::hypot(newAction.x-oldAction.x,newAction.y-oldAction.y)<.001f);++arcPreserved;}
  if(newMoved){assert(boss.GetExactDist2d(newAction.x,newAction.y)<=std::max(35.f,radius)+.001f);
   assert(std::hypot(newAction.x-bot.x,newAction.y-bot.y)<=5.001f);
   assert(ally.GetExactDist2d(newAction.x,newAction.y)>bot.GetExactDist2d(&ally));if(!oldMoved)++arcAdded;}
  ++arcStates;++count;
 }
 assert(arcPreserved>0&&arcAdded>0);
 std::printf("ARC: %d radial states, %d original targets preserved, %d previously blocked states admitted; missing/high floor rejected\n",arcStates,arcPreserved,arcAdded);
'''
code = code.replace(' std::printf("PASS:', checks + ' std::printf("PASS:', 1)
with tempfile.TemporaryDirectory(prefix='hos-arc-check-') as temp:
    source = Path(temp) / 'check.cpp'
    binary = Path(temp) / 'check'
    source.write_text(code)
    subprocess.run(['clang++', '-std=c++20', '-Wno-unused-variable', str(source), '-o', str(binary)], check=True)
    subprocess.run([str(binary)], check=True)
