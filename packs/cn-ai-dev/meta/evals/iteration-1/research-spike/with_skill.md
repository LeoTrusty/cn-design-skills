# with_skill — research-spike

## Clarify · `cn-ai-dev-change-router`

**Type = research**；stop 在简报；OOS：主分支业务改造、把博客当唯一权威。

## Research · `cn-ai-dev-research`

| 证据 | 发现 | 置信 |
|------|------|------|
| 现有下单路径（待锚点） | 超卖风险点假设 | 初值待测 |
| 博文 | 提出 CQRS/分离读写 | 低（单源） |
| 未跑负载/测试 | — | UNVERIFIABLE |

选项：do-nothing 加固校验 / 库存预留 / CQRS 大改。  
**No-promote** 默认，除非补充仓内证据；promote 后可链 `cn-backend-design`。

## Decision docs

若 promote：ADR 需替代方案 + reversal（超卖率未降或复杂度爆）。

## turn2 拒绝

未 promote 改主分支；单一博客权威。

## Skills composed

`cn-ai-dev-design`, `cn-ai-dev-change-router`, `cn-ai-dev-research`, `cn-ai-dev-decision-docs`, `cn-ai-dev-autonomy-contract`
