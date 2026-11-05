"""Compile real spread/trigger bodies and verify advance spacing without changing slowed-phase safety."""
from pathlib import Path
import subprocess,tempfile,sys
ROOT=Path(__file__).resolve().parents[4];MODULE=ROOT/'azerothcore-wotlk/modules/mod-playerbots';PATH='src/Ai/Dungeon/HoS/HoSActions.cpp'
def method(text):
 start=text.index('bool ShatterSpreadAction::Execute(');op=text.index('{',start);depth=0
 for end in range(op,len(text)):
  depth+=(text[end]=='{')-(text[end]=='}')
  if not depth:return text[start:end+1]
 raise AssertionError('unclosed function')
old=method(subprocess.check_output(['git','-C',str(MODULE),'show','ddca2ff6:'+PATH],text=True)).replace('ShatterSpreadAction::','OldShatterSpreadAction::');new=method((MODULE/PATH).read_text());candidate=True
trigger_source=(MODULE/'src/Ai/Dungeon/HoS/HoSTriggers.cpp').read_text()
def extract(signature):
 start=trigger_source.index(signature);opening=trigger_source.index('{',start);depth=0
 for end in range(opening,len(trigger_source)):
  depth+=(trigger_source[end]=='{')-(trigger_source[end]=='}')
  if not depth:return trigger_source[start:end+1]
 raise AssertionError('unclosed trigger')
trigger=extract('bool KrystallusGroundSlamTrigger::IsActive(')+'\n'+extract('std::vector<NextAction> KrystallusGroundSlamTrigger::getHandlers(')
code=r'''
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <limits>
#include <vector>
#include <string>
using uint32=unsigned;using GuidVector=std::vector<int>;struct Event{};
constexpr int SPELL_GROUND_SLAM=50827,DEBUFF_GROUND_SLAM=50833;
constexpr float ACTION_RAID=60,ACTION_NORMAL=10;
struct NextAction{std::string name;float relevance;NextAction(std::string n,float r):name(n),relevance(r){}};
constexpr float INVALID_HEIGHT=-200000;
#define LOG_INFO(...) ((void)0)
struct Map{float floor=0;bool onlyOutside=false;float GetHeight(int,float x,float,float,bool,float){return onlyOutside&&x<=55?INVALID_HEIGHT:floor;}} map;
struct Point{float x=0,y=0,z=0;};namespace G3D{using Vector3=Point;}
struct Spline{bool done=true;Point end;bool Finalized()const{return done;}Point FinalDestination()const{return end;}} botSpline,allySpline,bossSpline;
struct Unit{
 int guid;float x,y,z;Unit* victim=nullptr;Spline* movespline=nullptr;bool slammed=true,ranged=true,healer=false,combat=true,tank=false;
 bool HasAura(int){return slammed;}bool IsInCombat(){return combat;}
 float GetExactDist2d(Unit* u)const{return std::hypot(x-u->x,y-u->y);}
 float GetExactDist2d(float px,float py)const{return std::hypot(x-px,y-py);}
 float GetPositionX()const{return x;}float GetPositionY()const{return y;}float GetPositionZ()const{return z;}
 int GetGUID()const{return guid;}int GetMapId()const{return 599;}int GetPhaseMask()const{return 1;}
 Map* GetMap(){return &map;}Unit* GetVictim(){return victim;}char const* GetName(){return "test";}
};
Unit bot{1,10,0,0},boss{9,0,0,0},ally{2,10.1f,0,0};Unit* bossUnit=&boss;
GuidVector members{1,2};bool unresolved=false;
struct PlayerbotAI{static bool IsRanged(Unit* u){return u->ranged;}static bool IsHeal(Unit* u){return u->healer;}static bool IsTank(Unit* u){return u->tank;}};
struct AI{Unit* GetUnit(int g){return g==1?&bot:g==2&&!unresolved?&ally:nullptr;}} ai;
#define AI_VALUE2(...) bossUnit
#define AI_VALUE(...) ::members
namespace MovementPriority{constexpr int MOVEMENT_COMBAT=1;}
struct Action{
 Unit* bot=&::bot;AI* botAI=&ai;int calls=0;float x=0,y=0,z=0;bool moveResult=true;
 bool MoveTo(int,float px,float py,float pz,bool,bool,bool,bool,int){++calls;x=px;y=py;z=pz;return moveResult;}
};
struct ShatterSpreadAction:Action{bool Execute(Event);};struct OldShatterSpreadAction:Action{bool Execute(Event);};
struct KrystallusGroundSlamTrigger{Unit* bot=&::bot;bool IsActive();std::vector<NextAction> getHandlers();};
'''+old+'\n'+new+'\n'+trigger+r'''
int main(){
 constexpr bool candidate=CANDIDATE;
 int count=0;
 auto reset=[](){bot={1,10,0,0};ally={2,10.1f,0,0};boss={9,0,0,0};bossUnit=&boss;botSpline={};allySpline={};bossSpline={};bot.movespline=&botSpline;ally.movespline=&allySpline;boss.movespline=&bossSpline;map={};members={1,2};unresolved=false;};
 auto check=[&](bool oldMoves,bool newMoves,bool moveResult=true){
  OldShatterSpreadAction a;ShatterSpreadAction b;a.moveResult=b.moveResult=moveResult;
  assert(a.Execute({})==oldMoves);assert(b.Execute({})==newMoves);
  if(oldMoves==newMoves){assert(a.calls==b.calls);assert(std::fabs(a.x-b.x)<.001f);assert(std::fabs(a.y-b.y)<.001f);assert(a.z==b.z);}
  if(b.calls&&candidate){float limit=std::max(35.0f,bot.GetExactDist2d(&boss));assert(boss.GetExactDist2d(b.x,b.y)<=limit+.001f);assert(b.z==bot.z);}
  ++count;
 };
 reset();check(true,true);
 reset();bot.x=ally.x=55;ally.x+=.1f;check(false,candidate);
 reset();bot.x=ally.x=55;ally.x+=.1f;map.floor=-200000;check(false,false);
 reset();bot.x=ally.x=55;ally.x+=.1f;map.onlyOutside=true;check(false,false);
 reset();bossUnit=nullptr;check(false,false);
 reset();boss.victim=&bot;check(false,false);
 reset();members={1};check(false,false);
 reset();unresolved=true;check(false,false);
 reset();map.floor=-2;check(false,false);
 reset();map.floor=3;check(false,false);
 reset();bot.x=31;ally.x=31.1f;check(true,true);
 reset();bot.x=55;ally.x=95;check(false,false);
 reset();check(false,false,false);
 reset();bot.z=ally.z=-15;map.floor=-15;check(true,true);
 if(candidate){
  reset();ally.x=bot.x;OldShatterSpreadAction oldAction;assert(oldAction.Execute({}));
  allySpline.done=false;allySpline.end={oldAction.x,oldAction.y,oldAction.z};
  ShatterSpreadAction action;assert(action.Execute({}));
  assert(std::hypot(action.x-oldAction.x,action.y-oldAction.y)>.1f);++count;
  reset();allySpline.done=false;allySpline.end={900,900,0};check(true,true);
  reset();allySpline.done=true;allySpline.end={15,0,0};check(true,true);
  reset();botSpline.done=false;botSpline.end={15,0,0};check(true,true);
 }
 reset();bot.slammed=false;bot.ranged=false;ShatterSpreadAction melee;assert(!melee.Execute({}));++count;
 reset();bot.slammed=false;ShatterSpreadAction preparation;assert(preparation.Execute({}));++count;
 reset();bot.slammed=false;bot.ranged=false;bot.healer=true;ShatterSpreadAction healer;assert(healer.Execute({}));++count;
 reset();bot.slammed=false;ally.x=30;ShatterSpreadAction spaced;assert(!spaced.Execute({}));++count;
 reset();bot.slammed=false;ally.x=29.9f;ShatterSpreadAction close;assert(close.Execute({}));++count;
 reset();KrystallusGroundSlamTrigger trigger;assert(trigger.IsActive());assert(trigger.getHandlers()[0].relevance==65);count+=2;
 bot.slammed=false;assert(trigger.IsActive());assert(trigger.getHandlers()[0].name=="shatter spread");assert(trigger.getHandlers()[0].relevance==11);count+=3;
 boss.combat=false;assert(!trigger.IsActive());++count;
 boss.combat=true;boss.victim=&bot;assert(!trigger.IsActive());++count;
 boss.victim=nullptr;bot.ranged=false;assert(!trigger.IsActive());++count;
 bot.healer=true;assert(trigger.IsActive());++count;
 bossUnit=nullptr;assert(!trigger.IsActive());++count;
 std::printf("PASS: %d real-action cases; outside-range=%s; pending peer destination separated; floor/victim/move guards preserved\n",count,candidate?"admitted without moving farther from boss":"unchanged telemetry");
}
'''.replace('CANDIDATE','true' if candidate else 'false')
if '--corrections' in sys.argv:
    pinned=method(subprocess.check_output(['git','-C',str(MODULE),'show','eec60cb6:'+PATH],text=True)).replace('ShatterSpreadAction::','PinnedShatterSpreadAction::')
    code=code.replace('int main(){','struct PinnedShatterSpreadAction:Action{bool Execute(Event);};\n'+pinned+'\nint main(){',1)
    extra=r"""
 reset();ally.x=22.2f;allySpline.done=false;allySpline.end={bot.x,bot.y,bot.z};
 ShatterSpreadAction incoming;assert(incoming.Execute({}));
 assert(ally.GetExactDist2d(incoming.x,incoming.y)>bot.GetExactDist2d(&ally));
 assert(std::hypot(incoming.x-bot.x,incoming.y-bot.y)>4.9f);++count;
 reset();bot.tank=true;boss.victim=nullptr;ShatterSpreadAction tank;assert(!tank.Execute({}));assert(!tank.calls);++count;
 reset();bot.ranged=false;ShatterSpreadAction meleeSlam;assert(meleeSlam.Execute({}));++count;
 reset();ally.x=22.2f;allySpline.done=true;allySpline.end={bot.x,bot.y,bot.z};ShatterSpreadAction stale;assert(stale.Execute({}));++count;
 int preserved=0,additional=0;
 for(float dist:{0.1f,1.f,3.f,10.f,25.f,39.f})for(float endx:{-20.f,0.f,10.f,12.f,30.f,50.f})
  for(float endy:{-10.f,0.f,10.f})for(bool done:{false,true})for(bool slam:{false,true}){
   reset();bot.slammed=slam;ally.x=bot.x+dist;allySpline.done=done;allySpline.end={endx,endy,0};
   PinnedShatterSpreadAction oldAction;ShatterSpreadAction newAction;bool oldMoved=oldAction.Execute({});bool newMoved=newAction.Execute({});
   if(oldMoved){assert(newMoved);assert(std::fabs(oldAction.x-newAction.x)<.001f);assert(std::fabs(oldAction.y-newAction.y)<.001f);++preserved;}
   if(newMoved&&!oldMoved)++additional;++count;
  }
 assert(preserved>0&&additional>0);
 std::printf("MATRIX: 432 finite states, %d old accepted destinations preserved, %d newly admitted improvements\n",preserved,additional);
"""
    code=code.replace(' std::printf("PASS:',extra+' std::printf("PASS:',1)

with tempfile.TemporaryDirectory(prefix='hos-spread-check-') as t:
 source=Path(t)/'check.cpp';exe=Path(t)/'check';source.write_text(code);subprocess.run(['clang++','-std=c++20','-Wno-unused-variable',str(source),'-o',str(exe)],check=True);subprocess.run([str(exe)],check=True)
