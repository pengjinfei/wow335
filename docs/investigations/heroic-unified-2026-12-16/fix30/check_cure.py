"""Check the retry calculation against Trigger::needCheck's 32-bit clock and the run's Spell.dbc."""
import struct
import sys
from pathlib import Path

mask = 2**32 - 1
for now in (1, 400, 12345, mask-200, mask):
    for gcd in (0, 1, 100, 999, 1000, 1001, 1500):
        start = (now - (1000-gcd if 0 < gcd < 1000 else 0)) & mask
        first = next(d for d in range(1,1001) if not start or ((now+d-start) & mask) >= 1000)
        assert first == (min(gcd or 1000, 1000) if start else 1)

spells = {}
with (Path(sys.argv[1])/'Spell.dbc').open('rb') as f:
    magic, count, fields, size, _ = struct.unpack('<4s4I', f.read(20))
    assert magic == b'WDBC' and size == fields*4 == 936
    for _ in range(count):
        b = f.read(size)
        sid = struct.unpack_from('<I', b)[0]
        if sid in (475, 42833, 43020, 42891, 55360):
            spells[sid] = struct.unpack_from('<II', b, 205*4)
            if sid == 475:
                assert struct.unpack_from('<II', b, 29*4) == (0,0)
assert len(spells) == 5 and set(spells.values()) == {(133,1500)}
print('GCD timing and DBC checked')
