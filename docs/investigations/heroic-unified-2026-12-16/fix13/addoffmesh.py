#!/usr/bin/env python3
"""Add off-mesh connections to an existing .mmtile without regenerating it.

Regenerating Gundrak with today's mmaps_generator gives another mesh altogether (3534 -> 14291 polygons, climb 1.6 ->
1.07 yd); this keeps the mesh the dungeon was validated on and only appends what dtCreateNavMeshData would have
written for the connections: two vertices and one polygon each, four spare links, one dtOffMeshConnection.
Both ends must lie in this tile (side 0xff). Layout: MmapTileHeader 56 | dtMeshHeader 100 | verts | polys | links |
detail meshes | detail verts | detail tris | bv tree | off-mesh connections   (Detour 7, DT_POLYREF64).

usage: addoffmesh.py <in.mmtile> <out.mmtile> "x y z  x y z  radius" ...   (world coordinates, both directions)
       addoffmesh.py --dump <file.mmtile>
"""
import struct
import sys

MM, DT = 56, 100
HEAD = "<5iI9i3f3f3ff"
SIZES = (12, 32, 16, 12, 12, 4, 16, 36)  # one element of each section, in file order
COUNTS = (7, 6, 8, 9, 10, 11, 12, 13)    # its count field in dtMeshHeader
POLY, CON = "<I6H6HHBB", "<6ffHBBI"
OFFMESH_POLY = 63 | (1 << 6)             # area 0xFF & 0x3f, type DT_POLYTYPE_OFFMESH_CONNECTION
NAV_GROUND = 0x01                        # not the generator's 0xFF: bots' filter excludes magma|slime|steep (0x16)


def sections(b):
    h = struct.unpack_from(HEAD, b, MM)
    out, o = [], MM + DT
    for size, field in zip(SIZES, COUNTS):
        out.append(b[o:o + size * h[field]])
        o += size * h[field]
    assert o == len(b) == MM + struct.unpack_from("<I", b, 12)[0], "unexpected tile layout"
    return list(h), out


def add(b, cons):
    h, (verts, polys, links, dmesh, dverts, dtris, bv, offs) = sections(b)
    assert h[13] == 0 and h[14] == h[6], "tile already has off-mesh connections"
    for n, (x0, y0, z0, x1, y1, z1, rad) in enumerate(cons):
        ends = (y0, z0, x0, y1, z1, x1)  # Detour stores (y, z, x)
        assert all(h[18 + k] <= ends[i + k] <= h[21 + k] for i in (0, 3) for k in (0, 2)), "an end lies outside the tile"
        v = h[7] + 2 * n
        verts += struct.pack("<6f", *ends)
        polys += struct.pack(POLY, 0, v, v + 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, NAV_GROUND, 2, OFFMESH_POLY)
        offs += struct.pack(CON, *ends, rad, h[6] + n, 1, 0xFF, 0)  # flags 1 = DT_OFFMESH_CON_BIDIR
    links += bytes(16 * 4 * len(cons))
    h[7] += 2 * len(cons)
    h[6] += len(cons)
    h[8] += 4 * len(cons)
    h[13] = len(cons)
    body = struct.pack(HEAD, *h) + verts + polys + links + dmesh + dverts + dtris + bv + offs
    out = bytearray(b[:MM]) + body
    struct.pack_into("<I", out, 12, len(body))
    sections(bytes(out))
    return bytes(out)


def dump(b):
    h, s = sections(b)
    print(f"polys {h[6]} verts {h[7]} links {h[8]} off-mesh {h[13]} base {h[14]}")
    for n in range(h[13]):
        con = struct.unpack_from(CON, s[7], 36 * n)
        poly = struct.unpack_from(POLY, s[1], 32 * con[7])
        ends = [struct.unpack_from("<3f", s[0], 12 * i) for i in poly[1:3]]
        print("  con", [round(v, 2) for v in con[:7]], "poly/flags/side/user", con[7:],
              "| poly flags/verts/areatype", poly[13:], "ends", [[round(v, 2) for v in e] for e in ends])


if __name__ == "__main__":
    if sys.argv[1] == "--dump":
        dump(open(sys.argv[2], "rb").read())
    else:
        data = add(open(sys.argv[1], "rb").read(), [tuple(map(float, c.split())) for c in sys.argv[3:]])
        open(sys.argv[2], "wb").write(data)
        dump(data)
