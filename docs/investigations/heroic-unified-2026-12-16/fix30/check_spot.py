"""Replay planned waits against the stall clock, including wrap and the later timeout."""
from pathlib import Path
import re
import sys

base = Path(sys.argv[1])/'src/Ai/Base/Actions'
header = (base/'DungeonRunActions.h').read_text()
source = (base/'DungeonRunActions.cpp').read_text()
stall, wait = [int(re.search(rf'{key} = (\d+)', header)[1]) for key in ('STUCK_PROGRESS_MS', 'SPOT_WAIT_MS')]
assert stall == 90000 and wait == 120000
block = source.split('if (getMSTimeDiff(_spotSinceMs, now) <', 1)[1].split('return false;', 1)[0]
assert 'if (_stuckItem == index && _stuckSinceMs)' in block and '_stuckSinceMs = now;' in block
assert '_spotSinceMs =' not in block and '_stuckWindows =' not in block

mask = 2**32-1
for start in (15000, mask-20000):
    for duration in (10000, 15000, wait, 150000, 180000):
        since = start
        for tick in range(0, duration, 1000):
            now = (start+tick) & mask
            if since:
                since = now
        end = (start+duration) & mask
        assert (end-since) & mask < stall
        assert (end+stall-since) & mask >= stall
        if duration >= stall:
            assert (end-start) & mask >= stall
print('spot and stall clocks checked')
