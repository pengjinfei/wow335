# Cross-dungeon regression: GD's final binary ws-gd-1212f (2026-12-12)

GD has run 31 consecutive clean runs (g11, g13, g14, g15). This is the one regression the skill asks for once a dungeon is stable.

## What changed since the last regression (`regress-gd-2026-12-12`, ws-gd-1212e, 26/28 kills)

- **Shared layer:** `MoveAheadFormation::GetLocation` (`Formations.cpp`). It applies only when the bot is swimming, and the formation spot is more than 10 yd below the leader and within 10 yd of him in 2D. The bot then takes the leader's spot. An independent review moved the change here and limited it to swimmers.
- **GD route only:** pack 377 is pulled on purpose; pack 878's Frenzy is skipped.
- **Runner fix:** PoS now uses the committed `KillOnInstanceData = 2:3`. The last regression aborted both PoS runs on a stale config.

## Plan

One run per dungeon, plus a second PoS and FoS. FoS wiped once last time; PoS never got a verdict.

- r1: vh, uk, ak, an, fos, nexus, hos, hol
- r2: up, dtk, cos, toc, pos, hor, pos, fos

The change is narrow, so one run each is enough to show it does nothing outside water.

## Metrics

- kills, deaths and aborts against the last regression;
- how often the guard fires outside GD: Playerbots.log `yd under the leader`. Expected 0 outside water.
