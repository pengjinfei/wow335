# vh_reflect2 FINDINGS (2026-12-08)

One variable over vh_reflect: a cast in progress is interrupted when its target now reflects it (PlayerbotAI::UpdateAI);
the reflect rule is one helper, TargetReflects, shared with the CanCastSpell check. Binary ws-vh-reflect2 375a1b0c….

- 8/8 kills, 0 deaths.
- Reflected casts (mage+shaman, miss=11): vh_awaitfollow 76 / vh_reflect 26 / vh_reflect2 5.
  Self-damage: 263,459 / 124,258 / 20,443.
- The 5 left: 4 Pendulum of Telluric Currents (60483, a trinket proc the bot does not cast) and 1 Lightning Bolt.
- Kill times (ms, sorted): 887805 890017 958902 959483 986609 1025619 1056708 1091764 (vh_reflect 889244-1047310).
