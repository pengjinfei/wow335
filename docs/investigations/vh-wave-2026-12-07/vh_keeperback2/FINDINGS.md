# vh_keeperback2 FINDINGS (2026-12-08)

Confirmation batch, same inputs as vh_keeperback (binary ws-vh-keeperback d373f6de…); run.py now pushes
instance_reset a year ahead and sets AC_RATE_INSTANCE_RESET_TIME=365 (verified: 71 rows per lane, env var in process).

- 8/8 kills, 2 deaths, 0 spawn-kills (fresh-portal deaths 1). vh_keeperback + vh_keeperback2: 16/16, 3 deaths.
- Tank within 6 yd of a keeper standing on its portal: 79% (vh_keeperback 77%, before 6–8%).
- Others' median distance to the portal at wave spawn (tank within 10 yd): 16.4 yd, 21% beyond 25 yd.

## Deaths (replays vh-keeperback2-realm5.html, -realm7.html)

- realm5 816 s, shaman at the middle hold (1892.3,805.7): middle-floor portal (index 5, 16 yd away) spawned a
  4-elite pack (30661/30662/30663/30961, age 6–7 s) that walked onto the group. The tank's last action was at 811.0 s,
  next was Righteous Defense at 815.4 s: about 4 s of no tank action while the pack hit the rogue, priest, then shaman
  (stun from Concussion Blow 52719, armor break). The shaman lost 18.5k in 10 s.
- realm7 49 s, mage: every damage source was the mage itself (22,163). Azure Raider (30668) casts
  Magic Reflection 60158 every 10–15 s (violet_hold.cpp npc_azure_raider); the mage kept casting Fireball / Frostfire
  into it (miss=11 reflect). playerbots has no general "target reflects spells" check, only per-boss ones (TOC Paletress,
  AQ40, ZA, UP). Self-damage over 3000 per run appears in most runs of every recent batch (mage and shaman, 5–40k);
  not a separate variable yet.
