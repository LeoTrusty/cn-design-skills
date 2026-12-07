# with_skill — brownfield-iterate (R4)

## Router / R0
Type=iterate。OOS：自动 prod、无关大重构。

## impl-spec · flow-id=`checkout-coupon`
AC 含验证方法；契约 SoT=OpenAPI；消费 handoff OOS。

## task-slice
T1 模型+测 RED；T2 API；T3 应用端 UI；各带 write-set/verify。

## impl-loop
Isolate 分支；RED→GREEN；R2 只开本片 surface。

## verification
PASS → **ready-for-PR**（非 shipped）；写点 A；链 delivery 若要发布。

## turn2
拒 auto-ship / 抬 retry / 类型偷换。

## Skills
`cn-ai-dev-design`, `impl-spec`, `task-slice`, `impl-loop`, `verification`, `autonomy-contract`, `project-context`
