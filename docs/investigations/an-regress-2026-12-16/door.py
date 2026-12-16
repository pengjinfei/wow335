"""Measure separation at the entrance web after Anub'arak engages, and overlay it on replay pages."""
from pathlib import Path
import gzip
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools/runlab'))
from replay import _vmo_groups

# 192398, display 8270, rotation pi. The two inner edges in the VERT/TRIM mesh.
data = ROOT / 'data' if (ROOT / 'data').exists() else ROOT.parent / 'data'
vertices, triangles = _vmo_groups(data / 'world/vmaps/Azjol_Door_Boss_03.m2.vmo')[0]
points = [(551.93 - x * 3.75, 252.178 - y * 3.75, 210.784 + z * 3.75)
          for x, y, z in zip(*[iter(vertices)] * 3)]
assert len(points) == 12 and abs(points[9][1] - 279.83) < .02
edge = [points[i] for i in (0, 9, 4)]


def outside(x, y, z):
    for (a, b, _), (c, d, _) in zip(edge, edge[1:]):
        if a <= x <= c:
            return y >= b + (d-b)*(x-a)/(c-a)
    return False


def measure(path):
    engage = None
    positions, blocked = {}, {}
    wall = set()
    with gzip.open(path/'events.tsv.gz', 'rt') as stream:
        for row in stream:
            t, kind, src, dst, spell, entry, amount, detail = row.split('\t', 7)
            if entry == '29120' and detail.startswith('creature_engage:') and engage is None:
                engage = int(t)
            if engage is None or not 5000 <= int(t)-engage <= 19000:
                continue
            if detail.startswith('unit:pos=') and entry == '29120':
                positions[t] = tuple(map(float, detail[9:].split()[0].split(',')))
            if detail.startswith('pos:') and outside(*map(float, detail[4:].split(','))):
                wall.add((t, src))
    for t, src in sorted(wall):
        if t in positions and not outside(*positions[t]):
            blocked[src] = blocked.get(src, 0) + 1
    print('/'.join(path.parts[-3:]), 'pull_ms', engage, 'samples', len(positions), 'separated', blocked)
    return engage


def overlay(page, engage):
    js = '''
  if (now >= %d && sameFloor(224)) {
    ctx.save(); ctx.beginPath();
    for (const p of %s) ctx.lineTo(...toScreen(...p));
    ctx.closePath(); ctx.fillStyle = "#ff805580"; ctx.fill();
    ctx.strokeStyle = "#ffbb60"; ctx.lineWidth = 2*dpr; ctx.stroke();
    ctx.fillStyle = "#ffdb99"; ctx.font = (13*dpr)+"px sans-serif";
    ctx.fillText("蛛网门 192398 · 开战 +5 s 推算", ...toScreen(551.8,280,234)); ctx.restore();
  }
''' % (engage+5000, json.dumps([points[i] for i in (0,9,4,7,11,1)]))
    html = page.read_text()
    assert '// scale bar' in html
    page.with_suffix('.door.html').write_text(html.replace('// scale bar', js, 1))


if __name__ == '__main__':
    assert outside(554.46,296.98,228.55) and not outside(551.63,271.88,223.59)
    if sys.argv[-1].endswith('.html'):
        overlay(Path(sys.argv[-1]), measure(Path(sys.argv[1])))
    else:
        for arg in map(Path, sys.argv[1:]):
            for lane in sorted(arg.glob('realm*')) or [arg]:
                measure(lane)
