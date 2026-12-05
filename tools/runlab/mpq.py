#!/usr/bin/env python3
"""Read files out of WoW 3.3.5 MPQ archives (format v1/v2; zlib and bzip2 sectors). Python 3.7, stdlib only.

usage: mpq.py <data dir> list <glob>            names matching glob, from the archives' (listfile)
       mpq.py <data dir> get <out dir> <name>... extract, the highest-priority archive wins (patches and locale last)
       mpq.py <data dir> get <out dir> @<file>  the names listed in a file, one per line
"""
import bz2
import fnmatch
import glob
import os
import struct
import sys
import zlib

CRYPT = [0] * 0x500  # indexed [kind * 0x100 + byte]
_seed = 0x00100001
for _i in range(0x100):
    _k = _i
    for _j in range(5):
        _seed = (_seed * 125 + 3) % 0x2AAAAB
        hi = (_seed & 0xFFFF) << 16
        _seed = (_seed * 125 + 3) % 0x2AAAAB
        CRYPT[_k] = hi | (_seed & 0xFFFF)
        _k += 0x100


def hash_string(s, kind):
    s1, s2 = 0x7FED7FED, 0xEEEEEEEE
    for ch in s.upper().replace("/", "\\").encode("latin-1"):
        s1 = (CRYPT[kind * 0x100 + ch] ^ (s1 + s2)) & 0xFFFFFFFF
        s2 = (ch + s1 + s2 + (s2 << 5) + 3) & 0xFFFFFFFF
    return s1


def decrypt(data, key):
    out, seed = bytearray(len(data) // 4 * 4), 0xEEEEEEEE
    for i in range(0, len(out), 4):
        seed = (seed + CRYPT[0x400 + (key & 0xFF)]) & 0xFFFFFFFF
        v = struct.unpack_from("<I", data, i)[0] ^ ((key + seed) & 0xFFFFFFFF)
        key = ((((~key) << 0x15) + 0x11111111) | (key >> 0x0B)) & 0xFFFFFFFF
        seed = (v + seed + (seed << 5) + 3) & 0xFFFFFFFF
        struct.pack_into("<I", out, i, v)
    return bytes(out) + data[len(out):]


class Archive:
    def __init__(self, path):
        self.path, self.f = path, open(path, "rb")
        self.base = 0
        while True:  # header is on a 512-byte boundary
            self.f.seek(self.base)
            if self.f.read(4) == b"MPQ\x1a":
                break
            self.base += 512
        self.f.seek(self.base)
        h = self.f.read(44)
        _, hsize, _, ver, shift, hpos, bpos, hcount, bcount = struct.unpack_from("<4sIIHHIIII", h)
        hi_hash = hi_block = 0
        if ver >= 1:
            hi_block_table, hi_hash, hi_block = struct.unpack_from("<QHH", h, 32)
        self.sector = 512 << shift
        self.f.seek(self.base + (hi_hash << 32) + hpos)
        raw = decrypt(self.f.read(hcount * 16), hash_string("(hash table)", 3))
        self.hashes = [struct.unpack_from("<IIHHI", raw, i * 16) for i in range(hcount)]
        self.f.seek(self.base + (hi_block << 32) + bpos)
        raw = decrypt(self.f.read(bcount * 16), hash_string("(block table)", 3))
        self.blocks = [struct.unpack_from("<IIII", raw, i * 16) for i in range(bcount)]

    def find(self, name):
        n = len(self.hashes)
        a, b, i = hash_string(name, 1), hash_string(name, 2), hash_string(name, 0) % n
        hit = None
        for _ in range(n):
            n1, n2, locale, _, block = self.hashes[i]
            if block == 0xFFFFFFFF:
                break
            if n1 == a and n2 == b and block != 0xFFFFFFFE:
                hit = block if hit is None or locale == 0 else hit
            i = (i + 1) % n
        if hit is None or not self.blocks[hit][3] & 0x80000000 or self.blocks[hit][3] & 0x02000000:
            return None  # absent, or a deletion marker
        return hit

    def read(self, name):
        bi = self.find(name)
        if bi is None:
            return None
        pos, csize, size, flags = self.blocks[bi]
        self.f.seek(self.base + pos)
        data = self.f.read(csize)
        key = None
        if flags & 0x10000:
            key = hash_string(name.replace("/", "\\").split("\\")[-1], 3)
            if flags & 0x20000:
                key = ((key + pos) ^ size) & 0xFFFFFFFF
        if flags & 0x01000000:  # single unit
            if key is not None:
                data = decrypt(data, key)
            return self._unpack(data, size) if flags & 0x200 and csize < size else data
        if not flags & 0x300:
            if key is not None:
                data = b"".join(decrypt(data[i:i + self.sector], key + k) for k, i in enumerate(range(0, len(data), self.sector)))
            return data[:size]
        count = (size + self.sector - 1) // self.sector
        table = data[:(count + 1) * 4]
        if key is not None:
            table = decrypt(table, key - 1)
        offs = struct.unpack_from("<%dI" % (count + 1), table)
        out = []
        for k in range(count):
            chunk = data[offs[k]:offs[k + 1]]
            if key is not None:
                chunk = decrypt(chunk, key + k)
            want = min(self.sector, size - k * self.sector)
            out.append(self._unpack(chunk, want) if len(chunk) < want else chunk)
        return b"".join(out)

    @staticmethod
    def _unpack(chunk, want):
        mask, body = chunk[0], chunk[1:]
        if mask & 0x10:
            body = bz2.decompress(body)
        if mask & 0x02:
            body = zlib.decompress(body)
        if mask & ~0x12:
            raise ValueError("unsupported compression 0x%02x" % mask)
        return body

    def names(self):
        lst = self.read("(listfile)")
        return [] if lst is None else [n for n in lst.decode("latin-1").replace("\r", "").split("\n") if n]


def archives(data_dir):
    """Lowest priority first: base archives, patches, then the locale's archives and patches."""
    def key(p):
        b = os.path.basename(p).lower()
        loc = os.path.basename(os.path.dirname(p)).lower() != "data"
        patch = b.startswith("patch")
        num = b.rsplit("-", 1)[-1].split(".")[0]
        return (loc, patch, int(num) if patch and num.isdigit() else (1 if patch else 0), b)
    paths = glob.glob(os.path.join(data_dir, "*.MPQ")) + glob.glob(os.path.join(data_dir, "*", "*.MPQ"))
    return [Archive(p) for p in sorted(paths, key=key)]


def main():
    data_dir, cmd = sys.argv[1], sys.argv[2]
    arcs = archives(data_dir)
    if cmd == "list":
        seen = set()
        for a in arcs:
            for n in a.names():
                if fnmatch.fnmatch(n.lower(), sys.argv[3].lower()) and n.lower() not in seen:
                    seen.add(n.lower())
                    print(n)
    elif cmd == "get":
        out = sys.argv[3]
        names = sys.argv[4:]
        if len(names) == 1 and names[0].startswith("@"):
            names = [n.strip() for n in open(names[0][1:], encoding="latin-1") if n.strip()]
        for name in names:
            for a in reversed(arcs):
                data = a.read(name)
                if data is not None:
                    path = os.path.join(out, name.replace("\\", "/"))
                    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
                    open(path, "wb").write(data)
                    print("%s  %d bytes  from %s" % (name, len(data), os.path.basename(a.path)))
                    break
            else:
                print("%s  not found" % name)


if __name__ == "__main__":
    main()
