Scripts behind ../ground-aoe-and-cleave.md. All read-only over the batch data.

  DATA=/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16
  mkdir out
  python3 scan.py  $DATA out            # out/ground.tsv (member x ground circle), out/cleave.tsv, out/melee_side.tsv, out/runs.tsv
  python3 ticks.py $DATA out/ground_ticks.tsv   # one row per damage tick taken inside a circle
  python3 gsum.py  > ground-summary.txt  # needs out/ground.tsv, out/runs.tsv
  python3 csum.py  > cleave-summary.txt  # needs out/cleave.tsv; creature names from the read-only DB
  python3 droploop.py $DATA 20 > droploop-summary.txt   # runs of >=20 AI ticks whose only successful action is `drop target`
  python3 aggro_at_cleave.py $DATA       # cleave splashes on a member another creature was targeting
  python3 rogue_own_target.py $DATA      # cleave splashes on the rogue: from the creature it was hitting, or another

Groups: base = r1-r8 (64 runs), fix = f2, f3, v1-v8 (80 runs), f1 = f1 (8 runs, listed apart).
