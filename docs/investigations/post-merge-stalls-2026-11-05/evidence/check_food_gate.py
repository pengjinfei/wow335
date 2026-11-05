"""Exercise both actual seated-recovery conditions with observed aura flags."""
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[4]
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots"
source = (MODULE / "src/Ai/Base/Actions/DungeonRunActions.cpp").read_text()
baseline = subprocess.run(
    ["git", "-C", str(MODULE), "show", "e0f7c0e0:src/Ai/Base/Actions/DungeonRunActions.cpp"],
    capture_output=True, text=True, check=True,
).stdout


def condition(text, marker):
    start = text.index(marker) + marker.index("(")
    depth = 0
    for end in range(start, len(text)):
        depth += (text[end] == "(") - (text[end] == ")")
        if depth == 0:
            return text[start:end + 1]
    raise AssertionError("Unclosed food condition")


code = r'''
#include <cassert>
#include <iostream>
enum { SPELL_AURA_MOD_POWER_REGEN, SPELL_AURA_MOD_REGEN };
constexpr unsigned AURA_INTERRUPT_FLAG_NOT_SEATED = 262144;
struct Member {
    bool sit, manaRegen, healthRegen;
    unsigned interrupt;
    bool IsSitState() const { return sit; }
    unsigned GetInterruptMask() const { return interrupt; }
    bool HasAuraType(int t) const {
        return t == SPELL_AURA_MOD_POWER_REGEN ? manaRegen : healthRegen;
    }
};
bool oldGate(Member* member) { return OLD; }
bool readyGate(Member* member) { return READY; }
bool regroupGate(Member* member) { return REGROUP; }
int main() {
    Member passive{true, true, false, 0}; // observed 42115/47821/57960
    assert(oldGate(&passive));
    assert(!readyGate(&passive) && !regroupGate(&passive));
    Member drink{true, true, false, 262272}; // observed 43183
    assert(oldGate(&drink) && readyGate(&drink) && regroupGate(&drink));
    Member food{true, false, true, AURA_INTERRUPT_FLAG_NOT_SEATED};
    assert(readyGate(&food) && regroupGate(&food));
    Member standing{false, true, true, AURA_INTERRUPT_FLAG_NOT_SEATED};
    assert(!readyGate(&standing) && !regroupGate(&standing));
    Member otherFlag{true, true, false, 128};
    assert(!readyGate(&otherFlag) && !regroupGate(&otherFlag));
    Member noRegen{true, false, false, AURA_INTERRUPT_FLAG_NOT_SEATED};
    assert(!readyGate(&noRegen) && !regroupGate(&noRegen));
    std::cout << "PASS: both real source gates reject passive regen; "
              << "food/drink wait preserved; standing/other interrupt/no-regen cases\n";
}
'''
code = code.replace("OLD", condition(baseline, "else if (member->IsSitState()"))
code = code.replace("READY", condition(source, "else if (member->IsSitState()"))
# The inner expression is the food term in the regroup gate's larger resource OR.
start = source.index("if ((member->IsSitState()")
code = code.replace("REGROUP", condition(source[start + 4:], "(member->IsSitState()"))

with tempfile.TemporaryDirectory(prefix="wow335-food-check-") as directory:
    cpp, binary = Path(directory) / "check.cpp", Path(directory) / "check"
    cpp.write_text(code)
    env = os.environ.copy()
    sdk = Path("/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk")
    if sdk.exists():
        env["SDKROOT"] = str(sdk)
    subprocess.run(["clang++", "-std=c++20", "-O2", str(cpp), "-o", str(binary)], check=True, env=env)
    subprocess.run([str(binary)], check=True, timeout=5)
