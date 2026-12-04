"""Emit tests of the actual C++ scorer; --run requires current compile authorization."""

import argparse
import gzip
import json
import re
import subprocess
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "azerothcore-wotlk").is_dir())
CORE = ROOT / "azerothcore-wotlk"
SOURCE = CORE / "modules/mod-playerbots/src/Ai/Dungeon/HoS/HoSActions.cpp"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    source = SOURCE.read_text()
    start = source.index("constexpr float TRIBUNAL_GAZE_CLEARANCE")
    end = source.index("bool IsTribunalHandoffPointSafe", start)
    body = source[start:end]
    code = r'''
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <limits>
#include <list>
#include <vector>
#include "G3D/Vector3.h"
#include "G3D/LineSegment.h"
namespace Movement { using PointsArray = std::vector<G3D::Vector3>; }
struct Creature
{
    G3D::Vector3 pos;
    float GetPositionX() const { return pos.x; }
    float GetPositionY() const { return pos.y; }
    float GetExactDist2d(float x, float y) const { return std::hypot(x-pos.x,y-pos.y); }
};
''' + body + r'''
int main()
{
    Creature gaze{{979.849f,372.315f,205.994f}};
    std::list<Creature*> gazes{&gaze};
    G3D::Vector3 const origin = gaze.pos;
    // Actual run2502 accepted endpoints; none left the damage circle.
    for (auto const end : {G3D::Vector3{982.236f,374.702f,205.994f},
                           G3D::Vector3{982.258f,374.724f,205.994f},
                           G3D::Vector3{982.254f,374.734f,205.994f}})
        assert(!std::isfinite(TribunalGazeEscapePathLength({origin,end},gazes,origin.z)));

    Creature simple{{0,0,0}};
    gazes = {&simple};
    assert(std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{12,0,0}},gazes,0)));
    assert(std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{0,7,0},{-8,8,0}},gazes,0)));
    assert(std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{0,0,0},{7.826f,0,0}},gazes,0)));
    assert(!std::isfinite(TribunalGazeEscapePathLength({},gazes,0)));
    assert(!std::isfinite(TribunalGazeEscapePathLength({{0,0,0}},gazes,0)));
    assert(!std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{5.99f,0,0}},gazes,0)));
    assert(std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{6,0,0}},gazes,0)));
    assert(!std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{0,0,-10},{12,0,0}},gazes,0)));
    assert(!std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{0,31,0},{12,0,0}},gazes,0)));
    assert(!std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{7,0,0},{3,0,0},{12,0,0}},gazes,0)));
    assert(!std::isfinite(TribunalGazeEscapePathLength({{4,0,0},{0,0,0},{-12,0,0}},gazes,0)));
    Creature second{{6,0,0}};
    gazes.push_back(&second);
    assert(!std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{12,0,0}},gazes,0)));
    assert(std::isfinite(TribunalGazeEscapePathLength({{0,0,0},{0,12,0}},gazes,0)));
    std::puts("PASS: archived short endpoints, side exit, valid clipped end, clearance boundary, floor, detour, reentry and second gaze");
}
'''
    (HERE / "path-test.cpp.txt").write_text(code)
    # Read-only boundary calculation on real observations, independent of navigation availability.
    prior = HERE.parent / "tribunal-gaze-movement-2026-11-11/brann-checkpoint/gaze-actions.json.gz"
    actions = json.loads(gzip.open(prior, "rt").read())
    clearance = float(re.search(r"TRIBUNAL_GAZE_CLEARANCE = ([\d.]+)f", source)[1])
    results = []
    for action in actions:
        if action["begin"]["guid_low"] != 1147:
            continue
        for candidate in action["candidates"]:
            result = candidate["move_result"]
            if not result["result"].startswith("accepted_"):
                continue
            distance = candidate["submitted_center_distance_2d"]
            results.append(dict(app_ms=int(result["app_ms"]), distance=distance,
                                endpoint_pass=distance >= clearance))
    assert sum(not r["endpoint_pass"] for r in results) == 3
    assert sum(r["endpoint_pass"] for r in results) == 2
    (HERE / "historical-endpoints.json").write_text(json.dumps(results, indent=2) + "\n")
    print("Historical boundary check: 3 dangerous endpoints rejected; 7.826/12yd endpoints retained")
    if not args.run:
        print("C++ tests emitted, not compiled or executed (requires authorization)")
        return
    with tempfile.TemporaryDirectory(prefix="hos-gaze-path-test-") as temp:
        cpp, binary = Path(temp) / "test.cpp", Path(temp) / "test"
        cpp.write_text(code)
        subprocess.run(["clang++", "-std=c++20", "-I", str(CORE / "deps/g3dlite/include"), str(cpp),
                        str(CORE / "var/build/obj/deps/g3dlite/libg3dlib.a"), "-lz", "-o", str(binary)], check=True)
        subprocess.run([str(binary)], check=True)


if __name__ == "__main__":
    main()
