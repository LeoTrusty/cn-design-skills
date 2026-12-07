# Validate — cn-product distill r1

> 协议：`meta/skill-distill/SKILL.md`。allow-new-block = **no**。  
> 加深顺序（README）：problem-framing + mvp-cut + outcome-metrics → hypothesis + journey → handoff。  
> 原料见 `sources-*.md` / `claims-r1.jsonl` / `visited-urls.md`。博客是原料不是权威。

## Validate

| Claim（决策句） | 裁决 | Strength | Route / Landing |
|-----------------|------|----------|-----------------|
| 问题句去方案化：who + 情境 + 期望进展/后果；功能句通不过 rival test | ACCEPT | 默认 | `cn-product-problem-framing` |
| 情境触发优先于纯人设口号；多角色不可糊成「用户」 | ACCEPT | 默认 | `cn-product-problem-framing` |
| 相邻 job / 非目标在 framing 具名，作 OOS 种子 | ACCEPT | 默认 | `cn-product-problem-framing` |
| 具名 OOS 与 in-scope 同级（宜先写）；每条 = 名 + workaround + 可观察 revisit | ACCEPT | 默认 | `cn-product-mvp-cut` |
| MVP 能力 = 能证伪当前最危险假设的最小集（≠ 最少页面） | ACCEPT | 默认 | `cn-product-mvp-cut` |
| 砍梯：人工→自动；购买→自研；设置写死；第二人群/场景延后 | ACCEPT | 默认 | `cn-product-mvp-cut` |
| Later/延后无 revisit trigger → 不算有效决策记录 | ACCEPT | 默认 | `cn-product-mvp-cut` |
| 产品 YAGNI 底线不砍：数据不丢、密钥、金额权威校验、可行动错误提示、能看见验证的最小记录（技术深写链出 pack） | ACCEPT | 默认 | `cn-product-mvp-cut` + link |
| 争议切刀写 Decision 行；中途加项用 swap rule | ACCEPT | 可选 | `cn-product-mvp-cut` |
| 成功指标强迫切刀：价值已交付的 outcome 句（实体+窗）；只升不降的 vanity 不合格 | ACCEPT | 默认 | `cn-product-outcome-metrics` |
| 分 outcome / leading inputs / guardrails；臆测格标「初值待测」 | ACCEPT | 默认 | `cn-product-outcome-metrics` |
| AARRR 是诊断地图，非每场 framing 默认配方 | ACCEPT | 可选 | `cn-product-outcome-metrics` |
| 假设行：claim · 为何重要 · 如何证伪（事前阈值）· owner；MVP 薄表 3–7 | ACCEPT | 默认 | `cn-product-hypothesis-register` |
| 最危险假设优先（高打击×不确定 / 便宜验证）；一片 MVP 主验一条 | ACCEPT | 默认 | `cn-product-hypothesis-register` |
| 价值假设未立时，增长假设不抢主验 | ACCEPT | 默认 | `cn-product-hypothesis-register` |
| 旅程表：动词优先 2–4；列 empty\|error\|deny（或 N/A） | ACCEPT | 默认 | `cn-product-journey-priority` |
| 激活旅程的首用 empty 属 P0 级产品关注；分清 empty / 过滤空 / deny / error | ACCEPT | 默认 | `cn-product-journey-priority` |
| Handoff：目标 pack + 锁定决策 + 开放问题 + 禁止无触发重审拒做 | ACCEPT | 默认 | `cn-product-handoff` |
| Roadmap 条目需晋级触发，禁止 MVP 措辞藏 phase-2 | ACCEPT | 可选 | `cn-product-roadmap-evolution` |
| 必须以 MoSCoW/RICE 分数作默认切刀 | REJECT | — | 计分剧场 |
| 每个产品必须选数值型 North Star（如 DAU） | REJECT | — | 常 vanity；先写价值句 |
| 把 BFF/路由/QPS 写进产品 framing 当需求 | REJECT | — | ownership 越界 |

## Landed（2026-12-07，用户确认直接落地）

| Skill | 改动 |
|-------|------|
| `cn-product-problem-framing` | Method + rival/evidence/situation 闸；OOS 种子 |
| `cn-product-mvp-cut` | OOS 三元组；砍梯；底线；Decision/swap；拒 MoSCoW 默认 |
| `cn-product-outcome-metrics` | outcome/inputs/guardrails；vanity 闸；初值待测；AARRR 可选 |
| `cn-product-hypothesis-register` | RAT；事前阈值；价值>增长；一片主验一条 |
| `cn-product-journey-priority` | empty\|error\|deny 表；首用 empty P0 |
| `cn-product-handoff` | 锁定字段加严 + 假设字段 + 反例 |
| `cn-product-roadmap-evolution` | 晋级触发表 |
| `cn-product-framing-diagram` | boundary / 状态标注；禁 logo 沙拉 |
| `cn-product-design` | Guardrails 对齐上述默认句 |

不新建积木。不写 provider。未 commit。

## 邻域不回归（本轮自检）

- Orchestrator Answer contract / Heading provenance / overlay Compose gates：**保留**。  
- 未把必须 BFF/SSR/微服务写进 product 默认。  
- REJECT 三条未进正文。  
- Smoke 提示仍在 `docs/design/simple_prompt.md`（设计会话再跑；本轮未改 fixture 正文）。
