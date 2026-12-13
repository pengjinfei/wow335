"""Pending (not applied): the player Wailing Souls picks stops chasing 'behind him' while he still tracks them,
and anyone in front goes round the side instead of through him along the beam. Apply only if W stays > 0 with H."""
root = "/Users/pengjinfei/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/src/Ai/Dungeon/FoS/"
h = open(root + "FoSTriggers.h").read()
a = "    SPELL_WAILING_SOULS         = 68899,\n"
assert h.count(a) == 1
open(root + "FoSTriggers.h", "w").write(h.replace(a, a + "    SPELL_WAILING_SOULS_TARGETING = 68912,\n"))
s = open(root + "FoSActions.cpp").read()
old = """    if (wailing)
    {
        float const behind = Position::NormalizeOrientation(boss->GetOrientation() + M_PI);"""
new = """    if (wailing)
    {
        // 68912 is a channel that tracks its target: until the cast ends he turns to whoever he picked, so for that
        // player "behind him" moves with them and running there only spins him round (2026-12-12 fos_all realm2:
        // ran through him twice, stood on the beam's start, died). Stay until the sweep starts.
        if (boss->FindCurrentSpellBySpellId(SPELL_WAILING_SOULS) && bot->HasAura(SPELL_WAILING_SOULS_TARGETING))
            return false;

        // From in front, the straight line to behind him runs along the beam: go round the side first.
        float const rel = Position::NormalizeOrientation(boss->GetAngle(bot) - boss->GetOrientation());
        float const side = rel > M_PI ? rel - 2 * M_PI : rel;
        float const behind = std::fabs(side) < M_PI / 2
            ? Position::NormalizeOrientation(boss->GetOrientation() + std::copysign(2 * M_PI / 3, side))
            : Position::NormalizeOrientation(boss->GetOrientation() + M_PI);"""
assert s.count(old) == 1
open(root + "FoSActions.cpp", "w").write(s.replace(old, new))
print("ok")
