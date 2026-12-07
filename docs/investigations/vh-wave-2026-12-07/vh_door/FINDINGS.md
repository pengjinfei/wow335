# Findings: vh_door (change 3, seal item 89; change 2 Xevozz rim exercised)

Batch: 8 runs, 20:10–20:31, binary ws-vh-pullnear, route ec4c3d36.

## Result: 6/8 kills, 0 seal breaches

| Realm | Result | Bosses | Invaders seen at the seal | Seal-seconds (rough) |
|---|---|---|---|---|
| 1 | wipe at 986 s | Ichoron, Xevozz (killed) | 5 | 110 |
| 2 | kill at 940 s | Cyanigosa at 893 s | 7 | 243 |
| 3 | kill at 1220 s | Cyanigosa at 1163 s | 10 | 226 |
| 4 | kill at 1056 s | Cyanigosa at 1007 s | 8 | 163 |
| 5 | wipe at 595 s | | 3 | 85 |
| 6 | kill at 1020 s | Xevozz (killed), Cyanigosa at 974 s | 7 | 136 |
| 7 | kill at 925 s | Cyanigosa at 872 s | 9 | 181 |
| 8 | kill at 1252 s | Cyanigosa at 1179 s | 9 | 248 |

The previous batch (vh_xevozz) had 2 breaches in 8 runs. The seal-seconds estimate is rough and over-counts; see vh_xevozz/FINDINGS.md.

## Xevozz at the east rim: 2/2 killed, 0 deaths

| Realm | Engage | First volley | First merge | Second volley | Xevozz dies |
|---|---|---|---|---|---|
| 1 | 623 s | 641 s, about 3.7k each, before the merge | 643 s; again at 652 s | 661 s, 2.2k, Arcane Power expired | 669 s (46 s fight) |
| 6 | 643 s | 659 s, 3.6k | 661 s; again at 670 s | 679 s, 3.6k | 687 s (44 s fight) |

- Before this change the record was 7 wipes out of 7.
- The margin is about 2 s, as predicted: the first merge lands 20 s after engage, the first volley 16–20 s.

## The two wipes: the south ledge portal (location 4, 1890.6, 753.5, 48.7)

| Realm | What happened |
|---|---|
| 5 | The healer died on the ledge at 198 s. The leader skipped the Portal Keeper twice ("no progress for 90s"; approach los=false, moved=false). Members died at 278–301 s. |
| 1 | One member died at 878 s in the middle; killer = self, not investigated. The other four died on the south ledge at 958–986 s to Portal Keeper 30695 and its trash (Mage Slayers, Spellbreakers). |

Next: vh_portal (change 5) has the group wait at the open portal, so a keeper is fought where it steps out, not reached from the middle.
