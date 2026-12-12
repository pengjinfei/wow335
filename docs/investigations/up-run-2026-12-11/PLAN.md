# Utgarde Pinnacle heroic full run — baseline on main (2026-12-11)

User 2026-12-11 (/dungeon-run): new branch from main, push UP to stable kills (standard: 16 consecutive kills, 0 deaths).

## Why a baseline batch

The 12-11 regression ran UP twice (r3 realm 1/4: 2 kills, 3 and 1 deaths) on ws-regress-1211, which predates the
merge of the Pit of Saron shared layer (playerbots eb8c2ce0: standing-caster pull end, heal reach out of sight,
opening AoE gate, low-health saves). ws-main-1211 (sha 4165bd1a…) is main after that merge; nothing has run UP on it.

## History (12 finished runs: r3 ×2, pullmargin-up-1118 ×5, regress-up-1117 ×5)

- Skadi harpoon gauntlet: a damage dealer (mostly the rogue) dies 50–65 yd from the tank to Ymirjar Warrior / Witch
  Doctor / Harpooner melee in about 10 of 12 runs (the 1118 realm 3 wipe followed it).
- King Ymiron Bane: deaths in 7 of 10 older runs, 0 of 2 on r3.
- Scourge Hulk Mighty Blow on a ranged (4 old runs), Ymirjar Berserker chain 1158+1160 (r3 realm 1: tank + mage).

## Batch

`--plan 1:up,...,8:up --batch b1`, binary ws-main-1211, no source or config change. Metrics: kills, deaths per
segment (segments.py), gauntlet deaths (who, distance from the tank), Ymiron Bane deaths.

## b2 (after b1)

b1: 8/8 runs lost the harpoon carrier in the gauntlet, 40–86 yd from the tank (FINDINGS.md).
Change (route only, one line): Skadi `hold=330.9,-508.4,104.3` → `hold=482.3,-514.1,104.7`
(a first-wave harpooner spot, 7–11 yd from all three launchers); `from=` stays at the trigger.
Same binary ws-main-1211; run.py allows exactly this file with diff sha 70561068….

Why: the group fights at the launchers, where the adds arrive and where Skadi lands, so the carrier's
walk to a launcher is a few yards inside the group instead of 80 yd alone.

Metrics (gauntlet segment, along 838): gauntlet deaths per run (b1: 30 over 8 runs, 8/8 runs with one),
carrier deaths and their gap to the tank, Skadi kill, time from trigger to Skadi landing.
Risks: the leader walks east past un-pulled first-wave warriors (October east-hold trial 3/5); breath
passes start at x ≈ 452 and cover the launcher lane — watch Freezing Cloud damage and deaths near x 470.

## b3 (after b2)

b2: 7/8 kills, gauntlet deaths 30 → 8, but the harpoon carrier still died first in 5/8 runs, 48–60 yd ahead
of the tank: it picks a harpoon up mid-corridor and walks alone to the launcher at the add spawn.
Change (binary ws-up-1211a, sha 292b12af…; route as b2): a carrier waits with the group until the main tank
is within 25 yd of the launcher it would use; while waiting SkadiMultiplier lets it move as usual. Tank
dead → old behaviour. Human play is "whole group fights at the launchers"; this stops the lone walk, it
does not make the tank arrive sooner.
Metrics: carrier deaths and their gap to the tank (b2 5/8), gauntlet deaths (b2 8), kills (b2 7/8),
time from trigger to Skadi landing and harpoon hits (the carrier now holds the harpoon longer — missed
hover passes would show as a longer gauntlet). Risk: tank hovering at the 25 yd line → carrier oscillates.
If the gauntlet gets much longer, step 2 is the tank pushing to the launchers instead of stopping per add.

## b4 (after b3)

b3: carrier deaths 0/8, 7/8 kills, 3/8 deathless. The one Skadi wipe began with the healer killed by Freezing
Cloud while out of combat between gauntlet packs (sat down to eat in it); same in b1 realm1 and b2 realm6.
Change (binary ws-up-1211b, sha bba9f23b…): SkadiFreezingCloudTrigger finds Grauf with FindNearestCreature
instead of FindThreatTarget, so cloud avoidance also runs out of combat. Everything else as b3.
Metrics: Freezing Cloud deaths (b1–b3: 1 per batch, each led to a wipe), cloud damage taken per run
(b3 7–21k), gauntlet deaths, carrier deaths stay 0, kills. Risk: avoid action moves away from the nearest
breath trigger even without a cloud on it; now also out of combat, could make the group jitter in the lulls.

## b5 (after b4)

b4 switched the freezing-cloud avoid action on in the gauntlet for the first time and it made things worse
(cloud hits 0–36/run vs 2–8, gauntlet up to 221 s): it stepped off the nearest breath trigger whether or not
it held a cloud, pushing bots from one row into the other row's cloud.
Change (binary ws-up-1211c, sha a91933b2…): AvoidFreezingCloudAction only counts triggers with the cloud
aura and moves at MOVEMENT_FORCED to a reachable spot ≥ 5 yd from every clouded trigger (cloud radius 3 yd).
Metrics vs b3 (avoid action dead) and b4: cloud hits and damage per run, cloud deaths, gauntlet length,
gauntlet deaths, kills. Success = cloud damage at or below b3 with no out-of-combat cloud death.

## b6 (after b5)

b5: 8/8 kills, 6/8 deathless, Skadi clean. King Ymiron's Bane killed someone in 8 of 40 runs (b1 one wipe):
59302 hits every enemy within 10 yd of Ymiron each time he is struck; with attacks already stopped, what still
strikes him is DoTs already on him (Living Bomb/Ignite, Consecration/Seal of Vengeance, Flame Shock, poison,
wand). Non-tanks took 222 hits / 845k; healer and mage median 8.5 yd from him.
Change (binary ws-up-1211d, sha 9e6f9753…): while Bane is cast or up, a non-tank within 11 yd steps out to
13 yd (MOVEMENT_FORCED, reachability checked, ACTION_RAID+4), and YmironMultiplier stops every other movement
action of non-tanks until Bane ends. Human play: everyone but the tank off him during Bane.
Metrics: Bane hits and damage on non-tanks (b1–b5: 222 / 845k over 40 runs), Ymiron deaths (8/40), Ymiron
fight length, kills. Risk: keep-away vs melee chase oscillation (only a 5 s window, attacks already blocked).

## b7 (after b6)

No change: same binary ws-up-1211d and route as b6, a repeat to measure stability (target: 16 consecutive
deathless kills) and collect gauntlet add-aggro deaths (b4 realm4, b6 realm7) and Svala sacrifice deaths.

## b8 (after b7)

b6+b7 14/16 deathless; the one remaining failure is gauntlet packs going for a non-tank (b4 r4, b6 r7, b7 r1):
the tank pulled one add of a walking pack; the rest engaged the healer/mage 15–18 yd away and killed in 1.2 s.
Tank's first casts in b7 r1 were Divine Plea and a buff; Consecration 0.1 s after the healer died; in b6 r7
Righteous Defense at 0.8 s but Consecration +4.7 s and Avenger's Shield +6.3 s. User: the tank's AoE threat is late.
Change (UP only, binary ws-up-1211e, sha ad0979b4…): skadi tank pull next opens with Avenger's Shield when the add
has another gauntlet add within 8 yd; new trigger `skadi tank pack` (tank, Grauf up, ≥2 gauntlet adds within 8 yd)
→ consecration at ACTION_RAID+2; SkadiMultiplier blocks divine plea for the tank while a gauntlet add is within 30 yd.
Metrics: gauntlet engages on non-tanks and deaths, time from a pack's engage to the tank's first AoE threat,
tank mana (Divine Plea blocked), gauntlet length, kills/deathless.

## b9 (after the core read)

Cause of packs picking non-tanks: proximity aggro (20 yd detection, first player found, not nearest); see FINDINGS
"Core read". Change (binary ws-up-1211g, sha 299b7ab4…, diff sha 50e36a58…): Divine Plea block reverted (b8 drained
the tank); new `skadi hold back` — non-tanks, while Grauf lives and an out-of-combat gauntlet add is within 25 yd,
stop moving (action at ACTION_RAID+3, only when moving) and SkadiMultiplier zeroes their other movement except cloud,
breath side and harpoon actions. Avenger's Shield opener and Consecration-on-pack stay.
Metrics: share of gauntlet engages on non-tanks (b5–b8 19–26%), gauntlet deaths, gauntlet length, time the healer is
>40 yd from the tank during the gauntlet, kills/deathless. Risk: healer out of range while holding.
Authorization: user approved compiles and batches for the rest of the night (12-11 late).
