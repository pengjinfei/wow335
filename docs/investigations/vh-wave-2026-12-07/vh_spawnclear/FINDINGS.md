# vh_spawnclear FINDINGS (2026-12-08) — reverted

One variable over vh_reflect2: non-tanks beyond 25 yd of a portal and 22 yd of its walk while something is due
(binary ws-vh-spawnclear 09577e3c…). Patch kept as vh-files-with-spawnclear.diff (includes keeper-back (a)).

- 7/8 kills (realm3 wipe), 13 deaths (vh_reflect2: 8/8, 0). Tank idle spans >= 8 s: 8 (vh_reflect2: 1).
- Deaths to fresh spawns (killers.py): elite squad 5, keeper trash 1, the keeper itself 3 (realm3 wipe).
- Standoff did move: others' median distance to the portal at spawn 16.3 -> 26.0 yd, share > 25 yd 20% -> 71%.

## Why it got worse
- The rule fired wherever the tank was, and "await off portal" then held them there (stay). The route leader waits
  for everyone within GROUP_RANGE (35 yd) before moving on, so the tank stood at the middle hold ("waiting:
  Nhuhhzenfive 46 yd away") while the others stood 26-31 yd off the portal: 40-60 yd apart (tankat.py, realm1 104-115 s,
  realm8 569-576 s and 839-847 s). At spawn the tank was not at the portal, so what stepped out had only them.
- realm3 wipe (replay vh-spawnclear-realm3.html 855 s): priest and rogue off the Guardian's portal, tank at the middle
  hold 50 yd away; keeper invaders (age 2 s) killed both, then the Guardian and its waves the rest.
- For elites the window closed the moment they stepped out (the portal hides), so nothing kept the casters off them.

## For a next try
Only while the tank is at the portal (the old await condition), keep the window open after elites appear until the tank
has them, and do not let "stay" hold anyone beyond GROUP_RANGE of the tank.
