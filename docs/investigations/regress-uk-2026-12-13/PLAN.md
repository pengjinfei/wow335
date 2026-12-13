# Cross-dungeon regression: UK's final binary ws-uk-1213j (2026-12-13)

UK ran 16 consecutive clean runs on this binary (uk-run-2026-12-13 b12 + b13: 16/16 kills, 0 deaths, 0 aborts).
This is the one regression the skill asks for once a dungeon is stable.

## Shared-layer changes since the last regression (regress-gd-2026-12-12b, ws-gd-1212f, 15/16 kills)
- F5 / F8 / F9 pull layer (PullStrategy, PullTriggers, PullActions): pull-end grace after a throw, "fighting someone
  else" needs a victim, reached / not-coming dead band aligned to FollowDistance, no pull-back walk on in-combat
  targets. AK's line ran them verbatim (AK b9) and saw casters end pulls "not-coming" and one IsChaseLeashed
  healer-anchor wait.
- F12 sap approach (RtiAction TrashCcSapAction): hidden approach from the target's back, Distract, stage, hold.
- F13 purge (AttackerAuraDispelTrigger, "attacker to dispel"): the shaman purges any attacker carrying a strippable
  magic buff, not only its current target; healers keep the current target only.
- UK layer only: F10, F11, F14b; UK route F1-F4, F6.

## Plan
- q1: 1 vh, 2 gd, 3 ak, 4 an, 5 fos, 6 nexus, 7 hos, 8 hol
- q2: 1 up, 2 dtk, 3 cos, 4 toc, 5 pos, 6 hor, 7 ak, 8 hol
UK itself is covered by b12 + b13. AK and HoL get two runs: the pull layer touched AK, HoL had the lowest kill rate
at the last sync baseline.

## Metrics (events only: this runner archives no Playerbots.log)
- kills / deaths / aborts per dungeon against regress-gd-2026-12-12b;
- every death: wipe_trace + replay; abort: where and why;
- sap casts 51724 and Distract 1725 per run (events "spell" rows from the rogue), Purge 8012 casts per run.
