# fos_beam（ws-fos-1212j：核心临时诊断 fos-wail-beam）2026-12-13

8/8 击杀，0 团灭，2 死：realm7 被点名者死于 Wailing（4 跳），realm8 1149 在 Bronjahm 风暴阶段死（Magic's Bane 11.6k + 风暴 5k）。

## Wailing 光束的真实形状（根因）
- spell_custom_attr 给 68873 和 70324 都设了 4 = SPELL_ATTR0_CU_CONE_LINE。WorldObjectSpellConeTargetCheck 走 CONE_LINE 分支，用 Position::HasInLine：目标在 boss 前半圆（HasInArc π），且离光束中线的横向距离小于 boss 的 GetObjectSize（战斗距离 6.4）+ 目标的 GetObjectSize（约 1.5），即每侧约 7.9 码、总宽约 16 码的带子。锥形角度（spell_cone 5°）在这个分支里不用。
- 诊断核对（beamhit.py）：14 次命中横向距离 0.7–6.1 码、相对中线 1–77°；前半圆里横向 9 码以内的人没有一次漏打。和公式一致。
- 推论：
  1. 核心改动 H（spell_cone 复制到英雄版本）对这个法术没有作用，之前 fos_cone 的改善应归于同批的其他改动。H 是共享核心改动且无效 → 撤回，补丁存为 H-spell-cone-difficulty.reverted.diff。
  2. 被点名者开扫时一定在带子正中，"绕 60°"要横向走出约 8 码才安全，远处的人还会被同向转动的光束追着。
  → K3：在前半圆且在带内的人，取更短的一条路出带：横向走到中线外 halfWidth+1.5 码，或退到 boss 肩线后 2 码；带宽用核心同一公式（两者 GetObjectSize 之和）。出带后照 K2 绕到背后。

## Bronjahm
- realm8 1149 死于风暴阶段 Magic's Bane + 风暴；out_of_stack 39/203（fos_m 10/346），看下一批是否偶发。
