"""Check the actual recovery selection/guards using captured UP path geometry."""
from pathlib import Path
import os
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[4]
MODULE = ROOT / "azerothcore-wotlk/modules/mod-playerbots"
source = (MODULE / "src/Ai/Base/Actions/MovementActions.cpp").read_text()
baseline = subprocess.run(
    ["git", "-C", str(MODULE), "show", "e0f7c0e0:src/Ai/Base/Actions/MovementActions.cpp"],
    capture_output=True, text=True, check=True,
).stdout


def block(text):
    start = text.index("G3D::Vector3", text.index("bool MovementAction::StepTowardsNavmesh"))
    end = text.index("bot->GetMotionMaster()->MovePoint", start)
    return text[start:end]


header = (MODULE / "src/Ai/Base/Actions/MovementActions.h").read_text()
constants = "\n".join(
    re.findall(r"static constexpr float OFF_NAVMESH_(?:STEP|STEP_HEIGHT|SEARCH|DROP) = [^;]+;", header)
)
code = r'''
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <vector>
#define LOG_INFO(...) ((void)0)
namespace G3D { struct Vector3 { float x,y,z; }; }
constexpr int PATHFIND_NORMAL = 1;
struct Bot {
    G3D::Vector3 pos{509.1f,-345.0f,110.2f};
    bool los = true;
    float GetExactDist2d(float x,float y) const { return std::hypot(x-pos.x,y-pos.y); }
    float GetPositionZ() const { return pos.z; }
    bool IsWithinLOS(float,float,float) const { return los; }
};
struct Back {
    std::vector<G3D::Vector3> points;
    int type = PATHFIND_NORMAL;
    auto const& GetPath() const { return points; }
    int GetPathType() const { return type; }
};
struct Action {
    CONSTANTS
    Bot* bot;
    bool oldChoose(Back const& back,G3D::Vector3& chosen) {
        if (back.GetPath().empty()) return false;
        OLD_BLOCK
        chosen=reach; return true;
    }
    bool newChoose(Back const& back,G3D::Vector3& chosen) {
        if (back.GetPath().empty()) return false;
        NEW_BLOCK
        chosen=reach; return true;
    }
};
int main() {
    Bot bot; Action action{&bot}; G3D::Vector3 chosen;
    Back up{{{519.95f,-332.13f,109.62f},{515.96f,-332.47f,109.64f},
        {511.98f,-332.82f,109.69f},{507.99f,-333.16f,109.78f},
        {506.54f,-336.89f,112.25f},{507.58f,-340.75f,112.28f},
        {509.07f,-344.61f,110.37f},{509.10f,-345.00f,110.20f}}};
    assert(!action.oldChoose(up,chosen));
    assert(action.newChoose(up,chosen));
    assert(std::fabs(chosen.x-507.58f)<0.01f && std::fabs(chosen.z-112.28f)<0.01f);
    bot.los=false; assert(!action.newChoose(up,chosen)); bot.los=true;
    up.type=10; assert(!action.newChoose(up,chosen)); up.type=1;
    Back far{{{530,-345,110.2f},bot.pos}};
    assert(!action.newChoose(far,chosen));
    Back high{{{514,-345,115.2f},bot.pos}};
    assert(!action.newChoose(high,chosen));
    Back drop{{{514,-345,99},bot.pos}};
    assert(!action.newChoose(drop,chosen));
    Back unchanged{{{517,-345,110.2f}},4};
    assert(action.oldChoose(unchanged,chosen) && action.newChoose(unchanged,chosen));
    Back empty{}; assert(!action.newChoose(empty,chosen));
    std::cout << "PASS: captured UP reverse route recovers; normal-only/LOS/6yd/height/drop guards; "
              << "old partial route behavior and empty path preserved\n";
}
'''
code = code.replace("CONSTANTS", constants).replace("OLD_BLOCK", block(baseline)).replace("NEW_BLOCK", block(source))
with tempfile.TemporaryDirectory(prefix="wow335-nav-check-") as directory:
    cpp, binary = Path(directory) / "check.cpp", Path(directory) / "check"
    cpp.write_text(code)
    env = os.environ.copy()
    sdk = Path("/Library/Developer/CommandLineTools/SDKs/MacOSX26.sdk")
    if sdk.exists():
        env["SDKROOT"] = str(sdk)
    subprocess.run(["clang++", "-std=c++20", "-O2", str(cpp), "-o", str(binary)], check=True, env=env)
    subprocess.run([str(binary)], check=True, timeout=5)
