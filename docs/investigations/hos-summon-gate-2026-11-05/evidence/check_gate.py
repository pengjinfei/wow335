"""Compile actual old/current multiplier bodies against boundary-state fakes."""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
MODULE = ROOT / 'azerothcore-wotlk/modules/mod-playerbots'
FILE = 'src/Ai/Dungeon/HoS/HoSMultipliers.cpp'


def body(source):
    start = source.index('float KrystallusMultiplier::GetValue(')
    opening = source.index('{', start)
    depth = 0
    for end in range(opening, len(source)):
        depth += (source[end] == '{') - (source[end] == '}')
        if not depth:
            return source[start:end + 1]
    raise AssertionError('unclosed function')


old = body(subprocess.check_output(['git', '-C', str(MODULE), 'show', 'e72ee064:' + FILE], text=True))
new = body((MODULE / FILE).read_text())
code = r'''
#include <cassert>
#include <cstdio>
#include <set>
#include <string>
#include <vector>
using uint32=unsigned;
constexpr int SPELL_GROUND_SLAM=50827, DEBUFF_GROUND_SLAM=50833, NPC_KRYSTALLUS=27977;
#define LOG_INFO(...) ((void)0)
struct Threat{std::vector<int> own;auto const& GetThreatenedByMeList(){return own;}};
struct Unit{int entry=0;bool alive=true,combat=true;int GetEntry(){return entry;}bool IsAlive(){return alive;}bool IsInCombat(){return combat;}};
struct Bot:Unit{bool slammed=false;Threat threat;bool HasAura(int){return slammed;}Threat& GetThreatMgr(){return threat;}} bot;
Unit boss{27977},other{27978};Unit* ownBoss=&boss;Unit* target=nullptr;
struct Context{
 template<class T>T read(char const* key){return target;}
} context;
#define AI_VALUE2(...) ownBoss
#define AI_VALUE(type,name) context.read<type>(name)
struct Action{std::string name;explicit Action(std::string n):name(n){}virtual ~Action()=default;std::string getName(){return name;}};
struct MovementAction:Action{MovementAction():Action("move"){} };
struct ShatterSpreadAction:MovementAction{};
struct KrystallusMultiplier{Bot* bot=&::bot;float GetValue(Action*);};
struct OldMultiplier{Bot* bot=&::bot;float GetValue(Action*);};
''' + old.replace('KrystallusMultiplier::', 'OldMultiplier::') + '\n' + new + r'''
int main(){
 bool const candidate=CANDIDATE;
 int count=0;OldMultiplier a;KrystallusMultiplier b;
 for(auto const& name:{"fire elemental totem","earth elemental totem","mirror image","shadowfiend","feral spirit","army of the dead","summon gargoyle"}){
  Action summon(name);ownBoss=&boss;target=nullptr;assert(a.GetValue(&summon)==0);assert(b.GetValue(&summon)==0);++count;
  ownBoss=nullptr;target=nullptr;assert(a.GetValue(&summon)==1);assert(b.GetValue(&summon)==1);++count;
  target=&boss;assert(a.GetValue(&summon)==1);assert(b.GetValue(&summon)==(candidate?0:1));++count;
  target=&other;assert(b.GetValue(&summon)==1);++count;
 }
 Action attack("lightning bolt");MovementAction move;ShatterSpreadAction spread;
 ownBoss=&boss;target=nullptr;bot.slammed=false;assert(b.GetValue(&attack)==1);assert(b.GetValue(&move)==1);count+=2;
 bot.slammed=true;assert(b.GetValue(&attack)==1);assert(b.GetValue(&move)==0);assert(b.GetValue(&spread)==1);count+=3;
 ownBoss=nullptr;target=nullptr;assert(b.GetValue(&move)==1);++count;
 Action summon("fire elemental totem");target=&boss;bot.combat=false;
 assert(b.GetValue(&summon)==(candidate?0:1));++count;
 boss.alive=false;assert(b.GetValue(&summon)==1);++count;boss.alive=true;
 assert(b.GetValue(&attack)==1);assert(b.GetValue(&move)==1);count+=2;
 target=&other;assert(b.GetValue(&summon)==1);++count;
 std::printf("PASS: %d real-multiplier cases (%s), summons and movement boundaries\n",count,candidate?"candidate":"telemetry equivalence");
}
'''.replace('CANDIDATE', 'true' if '--candidate' in sys.argv else 'false')
with tempfile.TemporaryDirectory(prefix='hos-gate-check-') as folder:
    source = Path(folder) / 'check.cpp'
    exe = Path(folder) / 'check'
    source.write_text(code)
    subprocess.run(['clang++', '-std=c++20', str(source), '-o', str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
