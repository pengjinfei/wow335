#!/usr/bin/env python3
"""Replay one run as a self-contained HTML page: a floor plan with a time slider, to scrub to a wipe and watch it.

Input is one archived run (realmN/events.tsv.gz, as segments.py reads). Drawn from the archive:
  scene       the server's collision models (data/world/vmaps: walls, pillars, stairs, props) plus its navmesh
              (data/world/mmaps: walkable ground, also where there is only terrain), drawn in 3-D;
  members     position and resources every second (pos:/resource: rows), cast bar, dead/alive, 10 s trail;
  units       every creature near the group every second (unit: rows, mod-raidtest unit sampling: position, health,
              victim, cast). Archives older than that only have enemy positions at engage, combat holder and the
              killer in death_snapshot;
  events      damage, heals, casts, deaths, tank/heal action lists, team stage, route progress, falls, teleports;
  timeline    fighting bands, deaths, wipes; "collapse" = first death within 60 s before a wipe's last death.
Defaults are looked up in this checkout: data/world/vmaps, data/world/mmaps, data/world/dbc/Spell.dbc, the map's .route file;
--names (read-only mysql defaults, or $WOW335_MYSQL_RO_DEFAULTS) names creatures, in Chinese where the DB has it.

usage: replay.py <realm dir | events.tsv.gz> [--names ro.cnf] [--route R] [--vmaps DIR] [--mmaps DIR] [--dbc F] [-o out.html]
"""
import argparse
import array
import base64
import bisect
import collections
import glob
import gzip
import io
import json
import math
import os
import re
import struct
import subprocess

import mpq
from pathlib import Path

try:
    from PIL import Image  # decodes the client's BLP textures
except ImportError:
    Image = None

ROOT = Path(__file__).resolve().parents[2]
COLLAPSE_WINDOW_MS = 60000  # wipe-moment rule: first death in the 60 s before the last one
WIPE_GAP_MS = 60000         # deaths further apart than this belong to different wipes
RESOURCE = re.compile(r"hp=(\d+)/(\d+) power_type=(\d+) power=(\d+)/(\d+).*?alive=(\w+)(?: casting=(\d+) left_ms=(\d+))?")
UNIT = re.compile(r"pos=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+) o=(-?[\d.]+) hp=(\d+)/(\d+) alive=(\w+) combat=(\w+) "
                  r"hostile=(\w+) casting=(\d+)")
THREAT = re.compile(r" t\d=(\d+):(\d+)")
AURA = re.compile(r"left=(-?\d+) max=(-?\d+) harmful=(\w+)")
AOE = re.compile(r"id=(\d+) pos=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+) r=([\d.]+) left=(-?\d+)")
POS = re.compile(r"pos=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)")
KILLER = re.compile(r"killer_pos=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)")
ACTION_CHARS = 1500
DBC_NAME_FIELD = 136  # Spell.dbc 3.3.5: first of 16 locale name columns
DBC_ZHCN = 4          # zhCN is the fifth locale column
NAV_MARGIN = 40.0     # yards of floor plan kept around everything the run touched
NAV_Z_MARGIN = 15.0   # floors this far above/below the group's heights are dropped (e.g. junk terrain at z 0)
MMTILE_HEADER = 56    # AzerothCore MmapTileHeader before the Detour dtMeshHeader
DT_HEADER = 100       # sizeof(dtMeshHeader)
DT_POLY = 32          # sizeof(dtPoly) with DT_VERTS_PER_POLYGON 6
VMAP_MID = 32 * 533.33333  # vmap positions are (mid - x, mid - y, z) of the world's
MOD_M2, MOD_HAS_BOUND = 1, 4
MODE_BLEND = 2        # draw modes in the page: 0 opaque, 1 alpha-tested, 2 alpha-blended, 3 additive
TEXTURE_PX = 256      # client textures are shrunk to this many pixels on a side


def spell_names(b, ids):
    """{id: name} for the given spell ids, from a 3.3.5 Spell.dbc's bytes: Chinese where it has it, else the first
    locale."""
    if not b or not ids:
        return {}
    _, n, _, size, _ = struct.unpack_from("<4s4I", b)
    strings = 20 + n * size
    out = {}
    for i in range(n):
        rec = 20 + i * size
        sid = struct.unpack_from("<I", b, rec)[0]
        if sid in ids:
            offs = struct.unpack_from("<16I", b, rec + DBC_NAME_FIELD * 4)
            off = offs[DBC_ZHCN] or next((o for o in offs if o), 0)
            out[sid] = b[strings + off:b.index(b"\0", strings + off)].decode("utf8", "replace")
    return out


def creature_names(defaults, entries):
    """{entry: name}, Chinese where creature_template_locale has it, and the entries that are invisible triggers."""
    if not defaults or not entries:
        return {}, []
    sql = ("SELECT t.entry, COALESCE(l.Name, t.name), t.flags_extra & 128 FROM creature_template t "
           "LEFT JOIN creature_template_locale l "
           "ON l.entry = t.entry AND l.locale = 'zhCN' WHERE t.entry IN (%s)" % ",".join(sorted(entries)))
    text = subprocess.check_output(["/opt/homebrew/opt/mysql@8.4/bin/mysql", f"--defaults-extra-file={defaults}", "-N",
                                    "acore_world", "-e", sql], text=True)
    rows = [line.split("\t") for line in text.splitlines()]
    return {e: n for e, n, _ in rows}, [e for e, _, trigger in rows if trigger != "0"]


def load_route(path):
    nodes, items = [], []
    for line in Path(path).read_text().splitlines():
        body, _, comment = line.partition("#")
        f = body.split()
        if len(f) >= 5 and f[0] in ("node", "pack", "boss", "summoned", "gossip"):
            x, y, z = map(float, f[2:5])
            if f[0] == "node":
                nodes.append([x, y, z])
            else:
                radius = next((float(v[7:]) for v in f if v.startswith("radius=")), 0.0)
                items.append([f[0], float(f[1]), x, y, z, radius, comment.strip()])
    return {"nodes": nodes, "items": items}


def load_nav(mmaps, map_id, box, zlo, zhi):
    """Floor plan from the navmesh tiles of one map, cut to box=(minx,miny,maxx,maxy) and heights [zlo, zhi].

    Returns {"polys": [n, x1,y1,z1, ..., n, ...]} in tenths of a yard, and "edges": one mask per poly, bit k set when
    its edge k (vertex k to k+1) has no neighbour (a wall or a drop), bit 6+k when the neighbour is in another tile.
    Detour stores vertices as (y, z, x) in world terms.
    """
    polys, edges = [], []
    minx, miny, maxx, maxy = box
    q = lambda v: int(round(v * 10))
    for path in sorted(glob.glob(f"{mmaps}/{map_id:03d}????.mmtile")):
        b = Path(path).read_bytes()
        h = struct.unpack_from("<5iI9i3f3f3ff", b, MMTILE_HEADER)
        npoly, nvert = h[6], h[7]
        bmin, bmax = h[18:21], h[21:24]
        if bmax[2] < minx or bmin[2] > maxx or bmax[0] < miny or bmin[0] > maxy:
            continue
        vo = MMTILE_HEADER + DT_HEADER
        verts = struct.unpack_from(f"<{nvert * 3}f", b, vo)
        po = vo + nvert * 12
        for i in range(npoly):
            rec = struct.unpack_from("<I6H6HHBB", b, po + i * DT_POLY)
            vc, area_type = rec[14], rec[15]
            if area_type >> 6:  # off-mesh connection, not ground
                continue
            pts = [(verts[v * 3 + 2], verts[v * 3], verts[v * 3 + 1]) for v in rec[1:1 + vc]]
            cx = sum(p[0] for p in pts) / vc
            cy = sum(p[1] for p in pts) / vc
            cz = sum(p[2] for p in pts) / vc
            if not (minx <= cx <= maxx and miny <= cy <= maxy and zlo <= cz <= zhi):
                continue
            polys.append(vc)
            for x, y, z in pts:
                polys += [q(x), q(y), q(z)]
            neis = rec[7:7 + vc]
            edges.append(sum((1 << k) if n == 0 else (1 << (6 + k)) if n & 0x8000 else 0 for k, n in enumerate(neis)))
    return {"polys": polys, "edges": edges}


def _vmap_spawn(b, o):
    """One ModelSpawn at offset o: (flags, pos, rot, scale, name), next offset."""
    flags, _, _ = struct.unpack_from("<IHI", b, o)
    pos, rot, scale = struct.unpack_from("<3f", b, o + 10), struct.unpack_from("<3f", b, o + 22), struct.unpack_from("<f", b, o + 34)[0]
    o += 38 + (24 if flags & MOD_HAS_BOUND else 0)
    n = struct.unpack_from("<I", b, o)[0]
    return (flags, pos, rot, scale, b[o + 4:o + 4 + n].split(b"\0")[0].decode()), o + 4 + n


def _vmo_groups(path):
    """[(verts, tris)] of one model file: WMOD chunk, then GMOD groups of VERT, TRIM, MBIH (a BIH tree), LIQU."""
    b = Path(path).read_bytes()
    o = 8 + 12  # VMAP magic; WMOD id, size, root WMO id
    if b[o:o + 4] != b"GMOD":
        return []
    count, o, out = struct.unpack_from("<I", b, o + 4)[0], o + 8, []
    for _ in range(count):
        o += 24 + 8  # bound, MOGP flags, group WMO id
        nv = struct.unpack_from("<I", b, o + 8)[0]
        if not nv:  # GroupModel::writeToFile stops a group without geometry here: no TRIM, MBIH or LIQU follow
            o += 12
            continue
        verts = struct.unpack_from(f"<{nv * 3}f", b, o + 12)
        o += 12 + nv * 12
        nt = struct.unpack_from("<I", b, o + 8)[0]
        tris = struct.unpack_from(f"<{nt * 3}I", b, o + 12)
        o += 12 + nt * 12
        o += 4 + 24
        o += 4 + struct.unpack_from("<I", b, o)[0] * 4
        o += 4 + struct.unpack_from("<I", b, o)[0] * 4
        o += 8 + struct.unpack_from("<I", b, o + 4)[0]
        out.append((verts, tris))
    return out


def _euler_zyx(rot):
    """G3D Matrix3::fromEulerAnglesZYX(rot.y, rot.x, rot.z) in degrees, as ModelInstance builds it: Rz * Ry * Rx."""
    y, p, r = (math.radians(a) for a in (rot[1], rot[0], rot[2]))
    cz, sz, cy, sy, cx, sx = math.cos(y), math.sin(y), math.cos(p), math.sin(p), math.cos(r), math.sin(r)
    return ((cz * cy, cz * sy * sx - sz * cx, cz * sy * cx + sz * sx),
            (sz * cy, sz * sy * sx + cz * cx, sz * sy * cx - cz * sx),
            (-sy, cy * sx, cy * cx))


class ClientFiles:
    """The client's files by MPQ path, case ignored: read from its archives under root/Data (copied from the client,
    read with mpq.py), else from files extracted under root with their MPQ paths (mpq.py get)."""

    def __init__(self, root):
        root, self.arcs, self.loose = Path(root), [], {}
        if (root / "Data").is_dir():
            self.arcs = mpq.archives(str(root / "Data"))[::-1]  # highest priority first
            names = [n for a in self.arcs for n in a.names()]
        elif root.is_dir():
            for f in root.rglob("*"):
                self.loose[str(f.relative_to(root)).replace("/", "\\").lower()] = f
            names = list(self.loose)
        else:
            names = []
        self.models = {}  # base name -> MPQ path of WMOs and M2s: vmaps only know a model by its file name
        for n in names:
            base = n.rsplit("\\", 1)[-1].lower()
            if base.endswith((".wmo", ".m2")):
                self.models.setdefault(base, n)

    def read(self, name):
        if self.arcs:
            return next((d for d in (a.read(name) for a in self.arcs) if d is not None), None)
        f = self.loose.get(name.replace("/", "\\").lower())
        return f.read_bytes() if f else None


def _wmo_chunks(b, o=0, end=None):
    """(id, offset, size) of the chunks in a WMO file; ids are stored reversed ('REVM' is MVER)."""
    end = len(b) if end is None else end
    while o + 8 <= end:
        size = struct.unpack_from("<I", b, o + 4)[0]
        yield b[o:o + 4][::-1], o + 8, size
        o += 8 + size


def _wmo_render(client, root):
    """Render geometry of a client WMO: [(verts, uvs, colours, tris, materials)] per group, and each material's
    (texture, draw mode). Triangles of material 0xFF are collision only and dropped. root: its MPQ path."""
    b = client.read(root)
    motx, mats, ngroups = b"", [], 0
    for cid, o, n in _wmo_chunks(b):
        if cid == b"MOHD":
            ngroups = struct.unpack_from("<I", b, o + 4)[0]
        elif cid == b"MOTX":
            motx = b[o:o + n]
        elif cid == b"MOMT":
            for i in range(n // 64):
                blend, tex = struct.unpack_from("<II", b, o + i * 64 + 8)
                mats.append((motx[tex:motx.index(b"\0", tex)].decode("latin-1"), min(blend, MODE_BLEND)))
    groups = []
    for gi in range(ngroups):
        g = client.read(f"{root[:-4]}_{gi:03d}.wmo")
        if not g:
            continue
        verts = uvs = cols = tris = mopy = ()
        for cid, o, n in _wmo_chunks(g):
            if cid != b"MOGP":
                continue
            for sid, so, sn in _wmo_chunks(g, o + 68, o + n):
                if sid == b"MOPY":
                    mopy = g[so + 1:so + sn:2]  # material per triangle
                elif sid == b"MOVI":
                    tris = struct.unpack_from(f"<{sn // 2}H", g, so)
                elif sid == b"MOVT":
                    verts = struct.unpack_from(f"<{sn // 4}f", g, so)
                elif sid == b"MOTV" and not uvs:
                    uvs = struct.unpack_from(f"<{sn // 4}f", g, so)
                elif sid == b"MOCV" and not cols:
                    cols = g[so:so + sn]  # baked lighting, BGRA
        groups.append((verts, uvs, cols, tris, mopy))
    return groups, mats


def _m2_render(client, path):
    """Render geometry of a client M2 in its bind pose, from its first skin (Name00.skin): verts, uvs and
    [(tris, texture, draw mode)] per base-layer batch. Replaceable textures (creature skins) come back as None."""
    b = client.read(path)
    nv, ov = struct.unpack_from("<II", b, 60)
    nt, ot = struct.unpack_from("<II", b, 80)
    nrf, orf = struct.unpack_from("<II", b, 112)
    ntl, otl = struct.unpack_from("<II", b, 128)
    verts, uvs = [], []
    for i in range(nv):  # 48-byte vertex: position, bone weights and indices, normal, two uv sets
        verts += struct.unpack_from("<3f", b, ov + i * 48)
        uvs += struct.unpack_from("<2f", b, ov + i * 48 + 32)
    texs = []
    for i in range(nt):
        kind, _, n, o = struct.unpack_from("<4I", b, ot + i * 16)
        texs.append(b[o:o + n].split(b"\0")[0].decode("latin-1") if kind == 0 else None)
    blends = [struct.unpack_from("<HH", b, orf + i * 4)[1] for i in range(nrf)]
    lookup = struct.unpack_from(f"<{ntl}H", b, otl) if ntl else ()
    s = client.read(path[:-3] + "00.skin")
    if not s:
        return verts, uvs, []
    ni, oi, ntri, otri, _, _, nsub, osub, nbat, obat = struct.unpack_from("<10I", s, 4)
    look, tri = struct.unpack_from(f"<{ni}H", s, oi), struct.unpack_from(f"<{ntri}H", s, otri)
    subs = [struct.unpack_from("<6H", s, osub + i * 48) for i in range(nsub)]
    batches = []
    for i in range(nbat):
        _, _, sub, _, _, rf, layer, _, combo = struct.unpack_from("<4HhHHHH", s, obat + i * 24)
        blend = blends[rf] if rf < len(blends) else 0
        if layer or blend > 4:  # only base layers; modulate blends darken what is under them, skipped
            continue
        _, level, _, _, start, count = subs[sub]
        start += level << 16  # triangle starts past 65535 carry into level
        tex = texs[lookup[combo]] if combo < len(lookup) and lookup[combo] < len(texs) else None
        batches.append(([look[k] for k in tri[start:start + count]], tex, (0, 1, 2, 3, 3)[blend]))
    return verts, uvs, batches


class _Scene:
    """One vertex buffer (position, uv, colour) with triangles grouped by (texture, draw mode); texture "" is
    untextured grey. Draw modes: 0 opaque, 1 alpha-tested, 2 alpha-blended, 3 additive glow."""
    GREY = (158, 163, 178, 255)
    LIT = (128, 128, 128, 255)  # M2 props have no baked lighting

    def __init__(self, box, zlo, zhi):
        self.box, self.zlo, self.zhi = box, zlo, zhi
        self.pos, self.uv, self.col, self.draws = [], [], [], collections.defaultdict(list)

    def add(self, world, tris, uv=None, col=None, tex_of=None):
        """world: [(x, y, z)]; tris: flat indices; col: BGRA bytes per vertex, or a fixed RGBA;
        tex_of(t) -> (texture, mode) or None to drop triangle t."""
        minx, miny, maxx, maxy = self.box
        out = {}
        for t, i in enumerate(range(0, len(tris), 3)):
            key = tex_of(t) if tex_of else ("", 0)
            if key is None:
                continue
            p = [world[k] for k in tris[i:i + 3]]
            if (max(v[0] for v in p) < minx or min(v[0] for v in p) > maxx or max(v[1] for v in p) < miny
                    or min(v[1] for v in p) > maxy or max(v[2] for v in p) < self.zlo or min(v[2] for v in p) > self.zhi):
                continue
            for k in tris[i:i + 3]:
                if k not in out:
                    out[k] = len(self.pos) // 3
                    self.pos += world[k]
                    self.uv += uv[k * 2:k * 2 + 2] if uv else (0.0, 0.0)
                    self.col += (col if len(col or ()) == 4 else (col[k * 4 + 2], col[k * 4 + 1], col[k * 4], 255)) if col else self.GREY
                self.draws[key].append(out[k])

    def export(self, texture):
        """{"pos", "uv", "col", "idx": base64 arrays, "tex": [data URL], "draws": [[tex index, first, count, mode]]};
        texture(name) -> data URL or None (drawn grey then)."""
        enc = lambda fmt, v: base64.b64encode(array.array(fmt, v).tobytes()).decode()
        idx, draws, texs = [], [], []
        urls = {}
        for (name, mode), tri in sorted(self.draws.items(), key=lambda kv: kv[0][1]):  # opaque first, glow last
            if name and name.lower() not in urls:
                url = texture(name)
                texs += [url] if url else []
                urls[name.lower()] = len(texs) - 1 if url else None
            ti = urls.get((name or "").lower())
            if ti is None and mode == 3:
                continue  # a glow without its texture would be a solid sheet
            draws.append([-1 if ti is None else ti, len(idx), len(tri), mode])
            idx += tri
        return {"pos": enc("f", self.pos), "uv": enc("f", self.uv), "col": enc("B", self.col), "idx": enc("I", idx),
                "tex": texs, "draws": draws, "tris": len(idx) // 3}


def load_scene(vmaps, client, map_id, box, zlo, zhi):
    """The map's models that touch box and [zlo, zhi], in world coordinates, for the page's 3-D view.

    Spawns come from the server's vmaps: the map's .vmtile files, or its .vmtree when the map is one global model.
    A model's vertices go to the world as pos + R * (v * scale), then (mid - x, mid - y, z). A WMO whose client
    files client has (ClientFiles) is drawn from its render mesh with textures and baked
    lighting, an M2 prop from its mesh and textures; everything else from the server's collision triangles, grey.
    """
    spawns = {}
    tree = Path(f"{vmaps}/{map_id:03d}.vmtree")
    if tree.exists():
        b = tree.read_bytes()
        if not b[8]:  # not tiled: BIH after NODE, then GOBJ and the one spawn
            o = 13 + 24
            o += 4 + struct.unpack_from("<I", b, o)[0] * 4
            o += 4 + struct.unpack_from("<I", b, o)[0] * 4
            if b[o:o + 4] == b"GOBJ":
                spawns["global"] = _vmap_spawn(b, o + 4)[0]
    for path in sorted(glob.glob(f"{vmaps}/{map_id:03d}_*.vmtile")):
        b = Path(path).read_bytes()
        o = 12
        for _ in range(struct.unpack_from("<I", b, 8)[0]):
            sid = struct.unpack_from("<I", b, o + 6)[0]
            spawns[sid], o = _vmap_spawn(b, o)
            o += 4  # tree reference
    scene, models = _Scene(box, zlo, zhi), {}
    for flags, ipos, rot, scale, name in spawns.values():
        m = _euler_zyx(rot)
        place = lambda vs: [(VMAP_MID - (ipos[0] + m[0][0] * x + m[0][1] * y + m[0][2] * z),
                             VMAP_MID - (ipos[1] + m[1][0] * x + m[1][1] * y + m[1][2] * z),
                             ipos[2] + m[2][0] * x + m[2][1] * y + m[2][2] * z)
                            for x, y, z in ((vs[i] * scale, vs[i + 1] * scale, vs[i + 2] * scale)
                                            for i in range(0, len(vs), 3))]
        root = client.models.get(name.lower()) if client else None
        if root and flags & MOD_M2:
            if root not in models:
                models[root] = _m2_render(client, root)
            verts, uvs, batches = models[root]
            world = place(verts)
            for tris, tex, mode in batches:
                scene.add(world, tris, uvs, _Scene.LIT, lambda t: (tex or "", mode))
            continue
        if root:
            if root not in models:
                models[root] = _wmo_render(client, root)
            groups, mats = models[root]
            for verts, uvs, cols, tris, mopy in groups:
                tex_of = lambda t: mats[mopy[t]] if t < len(mopy) and mopy[t] < len(mats) else None
                scene.add(place(verts), tris, uvs, cols, tex_of)
            continue
        path = Path(vmaps) / (name if flags & MOD_M2 else name + ".vmo")
        if not path.exists():  # models without collision are not extracted
            continue
        if path not in models:
            models[path] = _vmo_groups(path)
        for verts, tris in models[path]:
            scene.add(place(verts), tris)

    def texture(name):
        b = client.read(name) if client and Image else None
        if not b:
            return None
        im = Image.open(io.BytesIO(b))
        im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
        im.thumbnail((TEXTURE_PX, TEXTURE_PX))
        out = io.BytesIO()
        im.save(out, "WEBP", quality=80)
        return "data:image/webp;base64," + base64.b64encode(out.getvalue()).decode()
    return scene.export(texture)


def load_specs(realm_dir):
    specs = {}
    for roster in sorted(Path(realm_dir).glob("rosters/*.tsv")):
        kv = dict(line.split("\t", 1) for line in roster.read_text().splitlines() if "\t" in line)
        low = re.search(r"Low: (\d+)", kv.get("guid", ""))
        if low:
            specs[low[1]] = kv.get("spec", "")
    return specs


def wipes(deaths, members, res):
    """[(collapse_ms, last_death_ms)] whenever every member is down: died in the last WIPE_GAP_MS or still lying dead.

    A member that died earlier and was never revived still counts (its resource rows say alive=false). The collapse
    point is the first death within COLLAPSE_WINDOW_MS before the last one.
    """
    def lying_dead(m, t):
        rows = res.get(m, [])
        i = bisect.bisect_right(rows, [t, float("inf")]) - 1
        return i >= 0 and not rows[i][6]

    out, cluster = [], []
    for t, who in sorted(deaths):
        cluster = [(ct, w) for ct, w in cluster if t - ct <= WIPE_GAP_MS] + [(t, who)]
        if out and t - out[-1][1] <= WIPE_GAP_MS:  # a member revived and died again inside the same wipe
            continue
        if all(m in {w for _, w in cluster} or lying_dead(m, t) for m in members):
            out.append((min(ct for ct, _ in cluster if ct >= t - COLLAPSE_WINDOW_MS), t))
            cluster = []
    return out


def build(events_file, specs=None):
    """Parse one archive into the page's payload (names, route and floor plan filled in by the caller)."""
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events_file, "rt")]
    rows = [r + [""] * (8 - len(r)) for r in rows]
    members = sorted({r[2] for r in rows if r[1] == "state" and r[7].startswith("resource:")})
    mset = set(members)
    pos = {m: [] for m in members}
    res = {m: [] for m in members}
    units, aoe, auras, cds = {}, {}, [], []
    maps = collections.Counter()
    events, enemies, stages, deaths, entries, spells = [], [], [], [], set(), set()
    last_stage = None
    for t_, kind, src, dst, spell, entry, amount, extra in rows:
        t = int(t_)
        if kind == "state":
            key, _, rest = extra.partition(":")
            if key == "pos" and src in mset:
                pos[src].append([t] + [round(float(v), 2) for v in rest.split(",")])
                maps[amount] += 1
            elif key == "unit" and src not in mset:
                m = UNIT.search(rest)
                if m:
                    x, y, z, o, hp, mhp, alive, combat, hostile, cast = m.groups()
                    u = units.setdefault(src, {"entry": entry, "s": []})
                    threat = [int(v) for pair in THREAT.findall(rest) for v in pair]  # [guid1, threat1, guid2, threat2]
                    u["s"].append([t, float(x), float(y), float(z), float(o), int(hp), int(mhp), alive == "true",
                                   combat == "true", hostile == "true", int(cast), dst, threat])
                    entries.add(entry)
                    if int(cast):
                        spells.add(int(cast))
            elif key == "aura":  # changes only: on (gained, restacked, refreshed) or off
                m = AURA.search(rest)
                on = rest.startswith("on")
                left, mx, harmful = (int(m[1]), int(m[2]), m[3] == "true") if m else (0, 0, False)
                auras.append([t, src, int(spell), int(amount) if on else 0, left, mx, harmful, dst])
                spells.add(int(spell))
                if src in mset and harmful and dst not in mset:  # an enemy's debuff on a member (not Weakened Soul and the like)
                    events.append([t, "aura", src, dst, int(spell), int(amount) if on else 0, ""])
            elif key == "cd" and src in mset:  # a cooldown started: value = ms left
                cds.append([t, src, int(spell), int(amount)])
                spells.add(int(spell))
            elif key == "aoe":
                m = AOE.search(rest)
                if m:
                    a = aoe.setdefault(m[1], {"spell": int(spell), "caster": src, "s": []})
                    a["s"].append([t, float(m[2]), float(m[3]), float(m[4]), float(m[5]), int(m[6])])
                    spells.add(int(spell))
            elif key == "resource" and src in mset:
                m = RESOURCE.search(rest)
                if m:
                    hp, mhp, pt, pw, mpw, alive, cast, left = m.groups()
                    cast, left = int(cast or 0), int(left or 0)
                    res[src].append([t, int(hp), int(mhp), int(pt), int(pw), int(mpw), alive == "true", cast, left])
                    if cast:
                        spells.add(cast)
            elif key == "team_stage":
                stage = rest.split()[0]
                if stage != last_stage:
                    stages.append([t, stage])
                    events.append([t, "stage", src, dst, 0, 0, extra])
                    last_stage = stage
            elif key in ("creature_engage", "combat_holder"):
                p = POS.search(rest)
                if p:
                    enemies.append([t, key, src, dst, int(entry), *map(float, p.groups())])
                entries.add(entry)
                events.append([t, "engage" if key == "creature_engage" else "holder", src, dst, 0, int(entry), extra[:240]])
            elif key in ("tank_actions", "heal_actions"):
                part, _, text = rest.partition(":")  # long lists are split into numbered chunks of one row each
                last = events[-1] if events else None
                if part != "0" and last and last[:3] == [t, "action", src]:
                    last[6] = (last[6] + text)[:ACTION_CHARS]
                else:
                    events.append([t, "action", src, dst, 0, 0, text[:ACTION_CHARS]])
            elif key == "tank_state":
                events.append([t, "tstate", src, dst, 0, int(entry), rest])
            elif key == "heal":
                events.append([t, "heal", src, dst, 0, int(amount), ""])
            elif key in ("route_progress", "fall_detect", "teleport", "cast_cancel", "phase=route_start"):
                events.append([t, "misc", src, dst, int(spell), 0, extra[:240]])
        elif kind == "damage":
            spells.add(int(spell))
            entries.add(entry)
            events.append([t, "damage", src, dst, int(spell), int(amount), entry])
        elif kind == "spell":
            spells.add(int(spell))
            events.append([t, "cast", src, dst, int(spell), 0, entry])
        elif kind == "death":
            if src in mset:
                deaths.append((t, src))
            k = KILLER.search(extra)
            if k:
                enemies.append([t, "killer", dst, src, 0, *map(float, k.groups())])
            events.append([t, "death", src, dst, 0, 0, extra[:240]])
    specs = specs or {}
    return {
        "members": [{"guid": m, "spec": specs.get(m, "")} for m in members],
        "pos": pos, "res": res, "units": units, "auras": auras, "cds": cds, "aoe": aoe, "events": events, "enemies": enemies, "stages": stages,
        "deaths": sorted(deaths), "wipes": wipes(deaths, mset, res),
        "end": max(int(r[0]) for r in rows) if rows else 0,
        "map": int(maps.most_common(1)[0][0]) if maps else 0,
        "spellIds": sorted(s for s in spells if s), "entries": sorted(e for e in entries if e not in ("", "0")),
    }


def pulls(units, members, triggers=(), gap=3000):
    """Packs as they went for the group: hostile units whose first sample attacking a member comes within `gap` ms
    of the previous one form one pull. [t, guids, first target, x, y, z, units of earlier pulls still attacking].
    "Attacking" needs a member as victim: a unit can be in combat for minutes without one (dormant, or busy with an escort)."""
    def attacking(s):
        return s[7] and s[8] and s[9] and s[11] in members

    starts = []
    for g, u in units.items():
        s = next((s for s in u["s"] if attacking(s)), None)
        if s and u["entry"] not in triggers:
            starts.append((s[0], g, s))
    out, last = [], None
    for t, g, s in sorted(starts):
        if out and t - last <= gap:
            out[-1][1].append(g)
        else:
            busy = sum(1 for p in out for h in p[1] if _attacking(units[h]["s"], t - 1000, members))
            out.append([t, [g], s[11], s[1], s[2], s[3], busy])
        last = t
    return out


def _attacking(samples, t, members):
    """Alive, in combat, a member as victim in its last sample at or before t, taken within 2.5 s."""
    i = bisect.bisect_right([s[0] for s in samples], t) - 1
    return i >= 0 and t - samples[i][0] <= 2500 and samples[i][7] and samples[i][8] and samples[i][11] in members


def extent(data):
    """(box, zlo, zhi) covering every member and unit position, padded."""
    pts = [p[1:4] for rows in data["pos"].values() for p in rows]
    pts += [s[1:4] for u in data["units"].values() for s in u["s"]]
    if not pts:
        return None
    xs, ys, zs = zip(*pts)
    zs = sorted(zs)
    lo, hi = zs[len(zs) // 200], zs[-1 - len(zs) // 200]  # ignore the odd fall-through sample
    return ((min(xs) - NAV_MARGIN, min(ys) - NAV_MARGIN, max(xs) + NAV_MARGIN, max(ys) + NAV_MARGIN),
            lo - NAV_Z_MARGIN, hi + NAV_Z_MARGIN)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run", help="realm dir of an archived run, or its events.tsv.gz")
    parser.add_argument("--names", default=os.environ.get("WOW335_MYSQL_RO_DEFAULTS"),
                        help="mysql defaults file (read-only account) for creature names")
    parser.add_argument("--route", help="default: the map's file in mod-playerbots/data/dungeon-routes")
    parser.add_argument("--vmaps", default=ROOT / "data/world/vmaps")
    parser.add_argument("--client", default=ROOT / "data/client",
                        help="the client's MPQs under DIR/Data, or files extracted from them (mpq.py get)")
    parser.add_argument("--mmaps", default=ROOT / "data/world/mmaps")
    parser.add_argument("--dbc", help="Spell.dbc; default: the client's (zhCN: Chinese names), else the server's")
    parser.add_argument("-o", "--out")
    args = parser.parse_args()

    run = Path(args.run)
    events_file = run / "events.tsv.gz" if run.is_dir() else run
    data = build(events_file, load_specs(events_file.parent))
    client = ClientFiles(args.client)
    dbc = (Path(args.dbc).read_bytes() if args.dbc else client.read("DBFilesClient\\Spell.dbc")
           or (ROOT / "data/world/dbc/Spell.dbc").read_bytes())
    data["spells"] = spell_names(dbc, set(data.pop("spellIds")))
    data["names"], data["triggers"] = creature_names(args.names, data.pop("entries"))
    data["pulls"] = pulls(data["units"], {m["guid"] for m in data["members"]}, set(data["triggers"]))
    for i, p in enumerate(data["pulls"]):  # into the log, in time order: [t, "pull", first unit, its target, 0, index]
        data["events"].append([p[0], "pull", p[1][0], p[2], 0, i, ""])
    data["events"].sort(key=lambda e: e[0])
    route = args.route or next(iter(sorted(glob.glob(
        str(ROOT / f"azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes/{data['map']}-*.route")))), None)
    data["route"] = load_route(route) if route else {"nodes": [], "items": []}
    ext = extent(data)
    data["nav"] = load_nav(args.mmaps, data["map"], *ext) if ext and data["map"] else {"polys": []}
    # models reach up to ceilings: keep 30 yards above the group, the page cuts them at its height anyway
    data["scene"] = load_scene(args.vmaps, client, data["map"], ext[0], ext[1], ext[2] + 30) if ext and data["map"] else None
    data["title"] = str(events_file.parent)

    page = (Path(__file__).parent / "replay.html").read_text()
    page = page.replace("/*DATA*/null", json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/"))
    out = Path(args.out) if args.out else events_file.parent / "replay.html"
    out.write_text(page)
    npoly = sum(1 for _ in _poly_starts(data["nav"]["polys"]))
    print(f"{out}  map={data['map']} members={len(data['members'])} units={len(data['units'])} "
          f"deaths={len(data['deaths'])} wipes={len(data['wipes'])} events={len(data['events'])} "
          f"floor_polys={npoly} model_tris={data['scene']['tris'] if data['scene'] else 0} textures={len(data['scene']['tex']) if data['scene'] else 0} route={Path(route).name if route else '-'}")


def _poly_starts(flat):
    i = 0
    while i < len(flat):
        yield i
        i += 1 + flat[i] * 3


if __name__ == "__main__":
    main()
