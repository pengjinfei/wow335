# 跨副本回归结果（ws-ak-1213s，2026-12-13）

## r1（vh,uk,gd,an,fos,nexus,hos,hol）：7/8
- 22:27 第一次启动失败：run.py 仍按旧模板把 realm1 端口当 8085（现为 45000），预检后断言"unexpected port owner"；改为全部 45000+n-1 后重跑（失败批次留在 r1-failed-port）。
- 击杀 7/8，死亡只在 HoS。
- HoS（realm7）Tribunal 团灭：1621 s 首个死者 1142 被三只黑暗符文保卫者近战（坦克把它们带近 12 码），1716–1725 s 余下四人被唤雷者闪电箭和保卫者打死。Tribunal 是 HoS 已知团灭段（见 hos-handoff89 / tribunal-* 记忆），本场护栏（spline into pit）0 次；与 AK 改动的关系待 r2 第二场 HoS 一起看。

## r2（uk,vh,an,gd,nexus,fos,hol,hos）：8/8，死 1
- HoL（realm7）595 s 熔渣坑：1165 站在原地不动（1342,-147），坦克把一堆熔渣（Slag 28585）带到 7 码内，熔渣碎裂的 Blast Wave 溅射 28k 打死。熔渣坑掉队/挨打是 HoL 已记录的遗留（hol-run-2026-12-12 FINDINGS 第 81–133 行），护栏 0 次，与 AK 改动无关。
- HoS（realm8）这次击杀、零死亡；两场 HoS 1/2，Tribunal 团灭属已知段。

## r3 启动失败与重启
- 00:03 预检拒跑：本机从没部署过魔环场景配置（魔环在 home-mbp 做）。把 mod-raidtest 的 heroic-oc-run-h5g.conf.dist 复制到 env/dist/etc/modules/（.conf 与 .dist，内容同 dist），并按 make-realm.sh 链接到 realm2–8。00:05 用 chain-r3.sh 从 r3 重跑。
- 魔环角色是新场景新角色（第一次在本机建），如中止先看 enter_reason。

## r3（up,dtk,cos,toc,pos,hor,oc,up）：8/8，死 1
- HoR（realm6）1301 s 逃亡段：1183 被两只笨拙的憎恶顺劈（11.8k）、呕吐（9.5k）和巫医暗影箭雨溅射打死，间距被双方各拉近 ~7 码。HoR"逃亡段顺劈打到远程"是用户定的遗留项（hor-full-run-progress），与 AK 改动无关。
- 魔环（realm7，本机首次部署场景）击杀、零死亡。
- 落坑拦截全批 1 次：UP realm1 领队从 z 88.4 走向 z 92.1，样条终点落到 z 77.4（低 11 码），拒绝一 tick，之后继续推进、击杀。与 b18 的那次同类（请求 z 被吸附后样条下落），代价一 tick。

## r4（dtk,cos,toc,pos,hor,oc,ak,ak）：8/8，死 2
- PoS（realm4）843 s Garfrost：元素萨满 1135 执行 PoS 层的 "garfrost hide behind rock"，向岩石走了 15 码，途中被 Deep Freeze 17.5k + 永冻溅射 9.3k 打死。死者不是治疗，AK 的共享层改动 M（StepIntoSight 只在 ReachPartyMemberToHeal 里）不涉及；护栏 0 次。
- AK（realm8）463 s：牧师被安卡哈织网者 Web Grab 拉走（被拉近 23.6 码）后被织网者和天灾漫步者近战打死，属 AK 已记录遗留（Web Grab）。
- AK 两路 1897 无死亡（1897 fight= 生效，两场 Bound 元素未再出现 not-coming 结束）。

## 结论
- 32 场 31 击杀；唯一未击杀是 HoS Tribunal 团灭（已知段）。死亡 5 人次分别落在 HoS Tribunal、HoL 熔渣坑、HoR 逃亡段顺劈、PoS Garfrost、AK Web Grab，都是各本已记录的遗留或已知段，倒推均不经过 AK 的共享层改动（F 佯攻、G 落坑拦截、M 治疗绕视线、L 领队等人停步、R 盗贼先斗篷）。
- 落坑拦截全回归 1 次（UP），代价一 tick。
- 按用户授权提交、合并 fork main（含 e9344565 魔枢改动）并推送；e9344565 上的合并只编译确认，不再回归（用户 23:2x 定）。
