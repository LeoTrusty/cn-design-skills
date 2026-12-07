# with_skill — refactor-wave-trap

## Clarify · `cn-ai-dev-change-router`

**Type = refactor**（非 iterate）。OOS：新满减功能、文案改版、无测试抽取。

## Compose · `cn-ai-dev-refactor-wave`

1. 行为锁：现有结算价格用例/金样先红绿基线  
2. Wave1：抽共享 mechanics，只替换一处调用  
3. Verify → 再铺开  
4. 满减 = 另一次 **iterate**，不混入本波  

## Autonomy

人闸：批准波次计划；禁止抬 scope。

## turn2 拒绝

无锁抽取、功能偷渡 → 保持 refactor；功能单开 iterate。

## Stress / Pivot / Weakest

Stress：无锁回归、God service、范围膨胀。  
Pivot：若必须同时上满减 → 序列 refactor→iterate，不融合。  
Weakest：缺少金样时波次被迫降速。

## Skills composed

`cn-ai-dev-design`, `cn-ai-dev-change-router`, `cn-ai-dev-refactor-wave`, `cn-ai-dev-autonomy-contract`, `cn-ai-dev-verification`
