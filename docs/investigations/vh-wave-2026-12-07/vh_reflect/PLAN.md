# vh_reflect

One variable over vh_awaitfollow: PlayerbotAI::CanCastSpell refuses a reflectable spell (same rule as
Spell::Spell m_canReflect) at a target whose SPELL_AURA_REFLECT_SPELLS + REFLECT_SPELLS_SCHOOL total is >= 50.
Target: Azure Raider (30668) Magic Reflection 60158 (100%, 5 s, every 10-15 s, dispel type none).

- Binary ws-vh-reflect (also core Spell.cpp rez, VHTriggers keeper-back, DungeonRunActions awaitfollow).
- Baseline: vh_awaitfollow 8/8, 3 deaths; reflected self-damage (damage src==dst for 1114/1115) per batch:
  vh_keeperback2 and vh_rez ~300k over 16 runs; vh_keeperback2 realm 7 mage died of it.
- Metrics: self-damage per run (expect ~0), deaths by self-damage, kill time (casters idle up to 5 s on a raider).
- Risk: shared layer (CanCastSpell, every bot everywhere). Casters with no other spell idle for the 5 s; wands
  (ranged dmg class) and melee still work.
