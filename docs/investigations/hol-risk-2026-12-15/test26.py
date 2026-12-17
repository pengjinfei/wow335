"""Compile the live cone predicate, then validate pull ordering and both action registrations."""
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(sys.argv[1])
folder = root / "src/Ai/Dungeon/HoL"
triggers = (folder / "HoLTriggers.cpp").read_text()
source = triggers[triggers.index("bool SteamExposed("):triggers.index("bool SteamFlankTrigger::")]
code = """
#include <cassert>
#include <cmath>
struct Position { float x, y; };
struct Unit {
    float GetExactDist2d(Position const* p) const { return std::hypot(p->x,p->y); }
    bool HasInArc(float arc, Position const* p) const { return std::abs(std::atan2(p->y,p->x)) <= arc/2; }
};
""" + source + """
int main(){
    Unit u;
    Position p[]={{-2,0},{-4,0},{15,0},{15.1f,0},{4,1},{4,3}};
    for(int i=0;i<6;i++) assert(SteamExposed(&u,&p[i]) == (i%2==0));
}
"""
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp) / "test"
    subprocess.run(["c++","-std=c++20","-x","c++","-","-o",exe],input=code,text=True,check=True)
    subprocess.run([exe],check=True)
strategy = (folder / "HoLStrategy.cpp").read_text()
for kind, names in [('Action',['steam flank','slag retreat']), ('Trigger',['steam flank','slag burst'])]:
    context = (folder / f"HoL{kind}Context.h").read_text()
    for name in names:
        assert context.count(f'creators["{name}"]') == 1 and f'"{name}"' in strategy
route = (root / "data/dungeon-routes/602-halls-of-lightning.route").read_text()
for index,axis,sign in [(155,1,-1),(369,0,1),(373,0,1)]:
    row, = [l for l in route.splitlines() if l.startswith(f"pack {index} ") and "side=0" in l]
    args = dict(a.split('=',1) for a in row.split('#')[0].split() if '=' in a)
    hold, pull, fight = [sign*float(args[k].split(',')[axis]) for k in ('hold','from','fight')]
    assert args['stay']=='1' and hold < fight <= pull < sign*float(row.split()[2+axis])
print("Steam, action registration and pull geometry passed")
