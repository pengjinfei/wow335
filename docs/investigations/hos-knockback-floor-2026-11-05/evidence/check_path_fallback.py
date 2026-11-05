"""Compile actual old/new SearchForBestPath bodies against captured and boundary path results."""
from pathlib import Path
import subprocess,tempfile
ROOT=Path(__file__).resolve().parents[4]
MODULE=ROOT/'azerothcore-wotlk/modules/mod-playerbots'
PATH='src/Ai/Base/Actions/MovementActions.cpp'
def method(text):
 start=text.index('const Movement::PointsArray MovementAction::SearchForBestPath(');opening=text.index('{',start);depth=0
 for end in range(opening,len(text)):
  depth+=(text[end]=='{')-(text[end]=='}')
  if depth==0:return text[start:end+1]
 raise AssertionError('unclosed function')
old=method(subprocess.check_output(['git','-C',str(MODULE),'show','e7f8a2c0:'+PATH],text=True)).replace('MovementAction::','OldMovementAction::')
new=method((MODULE/PATH).read_text())
code=r'''
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <limits>
#include <vector>
using uint32=unsigned;
constexpr float INVALID_HEIGHT=-200000.0f;
constexpr float PATH_UNDER_MAP_DEPTH=30.0f;
constexpr uint32 PATHFIND_NORMAL=1, PATHFIND_INCOMPLETE=4, PATHFIND_NOPATH=8, PATHFIND_NOT_USING_PATH=16;
struct Point { float x,y,z; Point operator-(Point const& p) const{return {x-p.x,y-p.y,z-p.z};} float length() const{return std::sqrt(x*x+y*y+z*z);} };
namespace G3D {using Vector3=Point;}
namespace Movement {using PointsArray=std::vector<Point>;}
struct Scenario {float requested=207.82f, ground=0, endGap=0, endRise=0; uint32 type=17; bool empty=false;} scenario;
struct Bot {float GetMapHeight(float,float,float) const{return scenario.ground;}};
struct PathGenerator {
 Movement::PointsArray points; uint32 type=scenario.type;
 explicit PathGenerator(Bot*){}
 bool CalculatePath(float x,float y,float z) {
  if (!scenario.empty)points={{958.14f,741.05f,207.82f},{x+scenario.endGap,y,z+scenario.endRise}};
  return true;
 }
 Movement::PointsArray const& GetPath() const{return points;}
 uint32 GetPathType() const{return type;}
 float getPathLength() const {return points.size()<2?0:(points.back()-points.front()).length();}
};
struct MovementAction {Bot* bot; const Movement::PointsArray SearchForBestPath(float,float,float,float&,int,bool,float);};
struct OldMovementAction {Bot* bot; const Movement::PointsArray SearchForBestPath(float,float,float,float&,int,bool,float);};
'''+old+'\n'+new+r'''
int main(){
 Bot bot;MovementAction current{&bot};OldMovementAction baseline{&bot};int count=0;
 auto check=[&](Scenario value,bool oldAdmits,bool newAdmits,bool normalOnly=false){
  scenario=value;float oz=0,nz=0;
  auto op=baseline.SearchForBestPath(956.69f,736.26f,value.requested,oz,5,normalOnly,8);
  auto np=current.SearchForBestPath(956.69f,736.26f,value.requested,nz,5,normalOnly,8);
  assert((oz!=INVALID_HEIGHT)==oldAdmits);assert((nz!=INVALID_HEIGHT)==newAdmits);
  if(oldAdmits==newAdmits){assert(oz==nz);assert(op.size()==np.size());}
  if(!newAdmits)assert(np.empty());++count;
 };
 check({},true,false); // H1: terrain 0, request 207.82, no navmesh shortcut.
 auto s=Scenario{};s.ground=INVALID_HEIGHT;check(s,true,false);
 s=Scenario{};s.type=PATHFIND_NORMAL;check(s,true,true); // Actual navmesh floor despite a vmap hole.
 s.ground=INVALID_HEIGHT;check(s,true,true);
 s=Scenario{};s.type=PATHFIND_NORMAL|PATHFIND_INCOMPLETE;check(s,false,false);
 s.type=PATHFIND_NOPATH;check(s,false,false);
 s=Scenario{};s.empty=true;check(s,false,false);
 s=Scenario{};s.endGap=4;check(s,false,false);
 s=Scenario{};s.type=PATHFIND_NORMAL;s.endRise=6;check(s,false,false);
 s=Scenario{};s.ground=s.requested;check(s,true,true); // Ordinary terrain shortcut is unchanged.
 s.type=PATHFIND_NORMAL;check(s,true,true); // Ordinary navmesh/stairs.
 s=Scenario{};s.ground=201;s.type=PATHFIND_NORMAL;check(s,true,true); // Valid lower nearby floor.
 check({},true,false,true);
 std::printf("PASS: %d actual-body cases; no-nav deep-floor shortcut rejected; valid ground/navmesh and boundaries preserved\n",count);
}
'''
with tempfile.TemporaryDirectory(prefix='hos-path-check-') as tmp:
 source=Path(tmp)/'check.cpp';exe=Path(tmp)/'check';source.write_text(code)
 subprocess.run(['clang++','-std=c++20','-Wall','-Wextra',str(source),'-o',str(exe)],check=True)
 subprocess.run([str(exe)],check=True)
