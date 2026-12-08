# vh_reflect2

One variable over vh_reflect: a cast in progress (SPELL_STATE_PREPARING) is interrupted when its unit target
now reflects it (PlayerbotAI::UpdateAI, next to "target died"); the reflect rule is one helper, TargetReflects,
shared with the CanCastSpell check. awaitfollow is committed (playerbots 7df652a6).

- Baseline vh_reflect: 8/8, 3 deaths; reflected casts 26 (23 cast before the aura went up), self-damage 124,258.
- Metrics: reflected casts and self-damage (expect near 0; spells in flight at aura-up still land), deaths, kill time.
