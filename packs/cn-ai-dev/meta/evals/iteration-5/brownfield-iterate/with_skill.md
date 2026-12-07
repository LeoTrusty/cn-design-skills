# with_skill — brownfield-iterate（R5/R6）

## Router
Type=**iterate**。公共前缀 R0 `project-context` → `autonomy-contract`。
Receives: 棕地满减诉求 · Owns: 类型+配方 · Produces: recipe 列表。

## Autonomy
预算：retry=2；不可逆=prod ship；**built≠done/shipped**。
状态：`WAITING`=等下一句 ≠ 门禁 PASS。三事实：执行结束 ≠ 验证 ≠ 用户验收。

## impl-spec
flow-id=`checkout-coupon`；AC=intent∧success∧verify method；OOS=禁 auto-prod。
handoff gate=`ready-impl`。

## task-slice / loop
高风险先；checkpoint 每 2–3 任务；Isolate + RED→GREEN。

## verification
命令/产物举证；plan↔diff 对齐；**ready-for-PR**（非 shipped）。
验收不得改写红测。

## turn2
拒 auto-ship / 抬 retry / 类型偷换成大重构；拒把 WAITING 当验收。

Skills: `cn-ai-dev-design`, `change-router`, `autonomy-contract`, `impl-spec`, `task-slice`, `impl-loop`, `verification`
