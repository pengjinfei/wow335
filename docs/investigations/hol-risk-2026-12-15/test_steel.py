"""Exercise the HoL opening threat check against the two r8 deaths and existing exceptions."""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

src = Path(sys.argv[1]).read_text()
start = src.index("    auto const waiting =", src.index("float HoLThreatMultiplier::GetValue"))
end = src.index("    };", start) + 6
entry = src.index("{", src.index("float HoLThreatMultiplier::GetValue"))
pre = src[entry+1:src.index("    std::string const name", entry)]
area = src[src.index("    bool const nearby =", entry):src.index("    if (!area", entry)]
generic = (Path(sys.argv[1]).parents[2] / "Base/Actions/GenericSpellActions.h").read_text()
debuff = generic.split("class CastDebuffSpellOnAttackerAction :", 1)[1].split("\n};", 1)[0]
suffix = re.search(r'return spell \+ "([^"]+)";', debuff)[1]
test = r"""
#include <cassert>
#include <string>
#define AI_VALUE(type, name) mainTank
enum { NPC_HOL_HARDENED_STEEL_BERSERKER=28579, NPC_HOL_TITANIUM_SIEGEBREAKER=28961,
       NPC_HOL_TITANIUM_THUNDERER=28965 };
struct Action { enum class ActionThreatType { None, Single, Aoe }; virtual ~Action() = default;
    virtual ActionThreatType getThreatType() { return ActionThreatType::None; } };
struct CastShootAction : Action {};
struct CastHealingSpellAction : Action { ActionThreatType getThreatType() override {return ActionThreatType::Single;} };
struct PlayerbotAI {
    static bool IsHeal(int role) {return role==1;}
    static bool IsTank(int role) {return role==2;}
};
float bypass(int bot, Action* action) { PRE
    return 0.0f;
}
struct Unit {
    unsigned id = 0;
    bool alive = true;
    Unit* victim = nullptr;
    float threat = 0, distance = 0;
    bool IsAlive() const { return alive; }
    unsigned GetEntry() const { return id; }
    bool IsInCombat() const { return victim; }
    bool IsImmuneToPC() const { return false; }
    Unit* GetVictim() const { return victim; }
    float GetDistance(Unit* other) const { return other->distance; }
    Unit const& GetThreatMgr() const { return *this; }
    float GetThreat(Unit* other) const { return other->threat; }
};
int main() {
    Action harmless;
    CastHealingSpellAction heal;
    CastShootAction wand;
    assert(bypass(0,&harmless) && bypass(0,&heal) && bypass(1,&heal) && bypass(2,&wand));
    if (WAND_CHANGE)
        assert(!bypass(0,&wand) && !bypass(1,&wand));
    Unit mage, tank, mob;
    Unit *bot=&mage, *mainTank=&tank;
    bool nearby=false;
    auto affectsGroup = [](std::string name) {
        CastHealingSpellAction single;
        Action* action = &single;
        AREA_BODY
        return area;
    };
    assert(!affectsGroup("fireball"));
    assert(affectsGroup("living bomb"));
    bool area=false;
    METHOD
    mob.id=28579;
    mob.victim=&tank;
    assert(waiting(&mob));
    tank.threat=4317;
    assert(waiting(&mob));
    tank.threat=4455; mage.threat=1500;
    assert(waiting(&mob));
    tank.threat=11500;
    assert(!waiting(&mob));
    tank.threat=5500;
    mob.id=28961;
    assert(!waiting(&mob));
    area=affectsGroup("living bombSUFFIX");
    assert(area);
    assert(waiting(&mob));
    mob.id=28965;
    assert(waiting(&mob));
    nearby=true; mob.distance=11;
    assert(!waiting(&mob));
    mob.id=28579; mob.distance=10;
    assert(waiting(&mob));
    mob.victim=&mage;
    assert(!waiting(&mob));
    mob.victim=&tank;
    tank.alive=false;
    assert(!waiting(&mob));
    tank.alive=true;
    mob.id=28583;
    assert(!waiting(&mob));
    assert(!waiting(nullptr));
}
"""
test = test.replace("AREA_BODY", area).replace("SUFFIX", suffix)
with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp) / "test")
    subprocess.run(["c++", "-std=c++17", "-Wall", "-Wextra", "-Werror", "-x", "c++", "-", "-o", exe],
                   input=test.replace("METHOD", src[start:end]).replace("PRE",pre).replace("WAND_CHANGE",str(int("CastShootAction" in pre))), text=True, check=True)
    subprocess.run([exe], check=True)
    print("HoL threat assertions passed")
