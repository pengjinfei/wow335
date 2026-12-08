# vh_reflect FINDINGS (2026-12-08)

One variable over vh_awaitfollow: CanCastSpell refuses a reflectable spell at a target with >= 50% reflect.
Binary ws-vh-reflect e2ef0b10….

- 8/8 kills, 3 deaths (all fresh-portal spawn deaths, none by self-damage). vh_awaitfollow 8/8, 3 deaths.
- Mage+shaman self-damage: vh_keeperback2 226,545 / vh_awaitfollow 263,459 / vh_reflect 124,258.
  Reflected casts (miss=11): 60 / 76 / 26.
- The remaining 26 (/private/tmp/refl.py): 23 were cast before Magic Reflection went up and landed after it
  (mostly Lightning Bolt 49238 and Fireball 42833 hard casts), 3 with the aura already up at cast start
  (vh_awaitfollow: 59 at start, 15 mid-cast, 2 unattributed). The check works; what is left needs the cast
  in progress interrupted (PlayerbotAI::UpdateAIInternal already interrupts a cast whose target died).
- Kill times (ms, sorted): vh_awaitfollow 864821-1096336, median ~922k; vh_reflect 889244-1047310, median ~975k.
  Within run-to-run spread; not measured per raider.

## Deaths (replays vh-reflect-realm4.html, -realm8.html)
- realm4 471 s priest (wand) 5 yd from the south portal at a keeper fight: an elite pack (30918 x2, 30961, age 4 s)
  stepped out and killed him in ~2.5 s while the keeper's Arcane Volley hit the group.
- realm4 670 s mage 12 yd from the NW portal: keeper trash (Raider 30668, Captain 30666, Stalker 32191, age 2 s).
- realm8 892 s shaman 16 yd from the east portal: elite pack (30661/30662 x2/30663, age 5 s).
Same spawn-kill family as earlier batches (0-2 per batch); not caused by this change.
