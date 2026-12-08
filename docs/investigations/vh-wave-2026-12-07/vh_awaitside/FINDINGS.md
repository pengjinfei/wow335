# vh_awaitside — FINDINGS

Binary `ws-vh-awaitside` 9c13b8f9…, playerbots `514440e3` + the `MoveOff` change (PLAN.md). 8 runs 09:43–10:04.

| | kills | deaths | spawn-kills (≤3 s) | killed by invaders ≤7 s old | tank idle ≥8 s |
|---|---|---|---|---|---|
| vh_pullend2b | 8/8 | 6 | 3 | 3 | 1 |
| vh_awaitside | 7/8 | 8 | 0 | 3 (realm3 4 s, realm7 5 s, realm8 7 s) | 0 |

The ≤3 s spawn-kill count went to 0 but the fresh-invader deaths did not: no improvement.

## realm 7, 545 s, mage: the change did not apply
The mage stood at (1906.64, 753.47) from 536 s: the due-east 16 yd point of the south ledge portal (1890.64, 753.47),
the same point as vh_pullend2b realm 3. The tank was on the stairs (1888.6, 770.4), 17 yd from the portal, so not "on
the portal" (< 12 yd) and the old rule ran: nearest the tank, ledge only (±3 yd). The south ledge is a narrow strip and
the stairs are 4–8 yd lower, so the east point wins from the stairs as well. The tank walked onto the portal at 544 s,
the wave (2 × 30667) stepped out and killed her. Fix incomplete: the stairs points must be allowed whatever the tank's
distance.

## realm 3, wipe 499–546 s: unrelated to the change (replay `replay/vh-awaitside-realm3.html#t=497`)
- Out of combat, the tank walked from the centre to Portal Keeper 30893 (alive 98 s) up the south stairs and across the
  south ledge portal (Low 119, the keeper's, still spawning). The rogue followed 8 yd behind and reached the portal at
  499.3 s as a wave stepped out: 30661 + 30961 + 30962 hit him 18,923 in one tick.
- The tank went on to the keeper (tank_state entry=30893 at 499 s) and left the three invaders on the healers: priest
  2.4k hp at 505 s, shaman dead 507 s (Reincarnation, dead again 517 s), priest 514 s, tank 541 s, mage 546 s.
- Two issues: the route crosses an active portal; the tank chooses the keeper over invaders hitting the healers.

## realm 8, 45 s, shaman
On the east ramp (1923.9, 818.0, 45.4) below the east portal (1936.1, 803.2, 53.4); the tank went back to the centre at
42–44 s and the first wave (32191 + 30666, spawned 38 s) killed her. Not a ring point; not traced further.

Replay pages were read by screenshot (chrome-devtools) at 494, 497.5, 505 s.
