# vh_ghost: await skips hidden portals (no-op; reverted)

Binary ws-vh-ghost 59b6c30e... (bf742070 + `IsVisible()` in the await), route 1246ffbf..., 22:40-23:03 2026-12-07.

**7/8 kills**, 4 deaths, 0 spawn-kills. Its premise was wrong (see vh_portal2/FINDINGS.md, realm 5): the next portal
opens only after the last one dies, so a hidden elite portal is never awaited - it is hidden while its elites are
out, and then the wave is in the room. The change was reverted before vh_standoff; this batch counts as a third run
of the vh_portal inputs: vh_portal + vh_portal2 + vh_ghost = 22/24.

## Realm 2: aborted, no progress for 300 s in the middle

- 413 s and 432 s: the priest and the mage died on the south-east ledge (not spawn-kills); the mage lay dead there
  until the leader went to the body at 655-700 s.
- 624-629 s: Portal Guardian 30660 at location 3 was sampled, alive, out of combat; after that neither it nor any
  trash is seen again, and no portal opens. The bosses stay in their cells, not attackable.
- That is InstanceCleanup (portal and trash despawned, bosses reset, waves stop until Sinclari is spoken to again):
  with players alive, only a broken seal does it. Elites 32191 and 30667 stood at the seal for 50-60 s at 470-532 s
  while the group was four.
- From 715 s the leader waited in the middle for a wave that never came ("waiting for the next wave of item=3").

Not done: the route does not speak to Sinclari again after a breach (known, see vh_door).
