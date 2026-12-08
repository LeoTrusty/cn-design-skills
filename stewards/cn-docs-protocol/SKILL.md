---
name: cn-docs-protocol
description: >
  Steward managed docs for AI-coding repos: classify tiers, ingest human drafts,
  promote/align/optimize protocol surfaces, enforce budgets and progressive
  disclosure, resolve minimal path config (standing/protocol/review/map/artifact/
  generated). Use for docs governance, review-root config, or "should this md
  be protocol". Do NOT use for domain architecture (cn-*-design), business JTBD
  (cn-product), or skill shell design (cn-skillware-design). Explicit when
  maintaining repo docs policy.
---

# Docs protocol（steward）

统一 **受管 md 的写入 / 升格 / 预算 / 路径配置**。成功标准是读集变小、假完成与双写变少——不是文档变多。

**不是** `cn-skillware-design`（skill 产品壳定稿）；**不是** `cn-ai-dev` 实现环正文（ai-dev **消费**读点与可配目录）。

## First action

1. 读本文件；按需打开 `references/`（**一层**，勿嵌套）。
2. 若问的是业务 JTBD / 付费 → **转** `cn-product-design`。
3. 若问的是 skill 产品壳 Surface/overlay/Host → **转** `cn-skillware-design`（可先经 `cn-tool-framing`）。
4. 若只是改业务代码且协议面已够 → **转** `cn-ai-dev-design`（本 skill 不抢实现环）。

## 短环（自有，不套家族 REASONING-LOOP）

```text
resolve config → mode → classify/ledger → write|reject → budget check → stop
```

| 步 | 读 | 产出 |
|----|-----|------|
| 0 配置 | `references/config-min.md` | 解析最小路径集（缺则给默认；禁功能开关爆炸） |
| 1 模式 | `references/modes.md` | scaffold \| ingest \| promote \| align \| optimize \| classify-only |
| 2 分层 | `references/tiers.md` | tier 标签 + 升格四条件 |
| 3 生命周期 | `references/lifecycle.md` | bootstrap 只 P0；optimize 以变少为准 |
| 4 图策略 | `references/diagram-policy.md` | 定向可薄 protocol；大图/生成图默认不升 standing |
| 5 预算/渐进 | `references/budgets.md` · `progressive-disclosure.md` | 五层披露 + standing 准入；超限 → relocate/condense；禁止默默涨顶 |
| 6 读集 | `references/changing-read.md` | 定意图/Changing（含 consume\|maintain\|edit）→触达 Map→R0/加读补丁；禁未定类型灌全 protocol |
| 闸 | `references/anti-patterns.md` | A–F 分组闸；标 EVAL 者优先进 evals |

## 输入（可很轻）

- 模式（或从意图推断）：scaffold / ingest / promote / align / optimize
- 目标仓根；可选配置文件路径（见 `config-min`）
- 人手草稿路径或粘贴（ingest）
- 改动类型 / 意图（consume|maintain|edit）/ 脏路径（align、changing-read）

轻提示：`docs/scenarios.md`。

## 输出合同（最小）

1. **Mode** + **resolved config**（路径表，可标注 default vs override）  
2. **Decision ledger**（每条事实）：`retain | rewrite | relocate | generate | reject-unmanaged | automate | promote | demote` + 理由  
3. **Tier 标签**（standing / protocol / index / generated / decision / artifact / unmanaged）  
4. **落盘计划或 diff 摘要**（只动受管路径；未升格不进默认读集）  
5. **Budget 报告**（超限项 + 处理：拆页/压缩/显式涨顶理由）  
6. 可选：**Read map 补丁**（Changing → Read）  
7. **Locked / open / non-goals**（配置键是否新增须过「earns a setting」）

升格 `protocol` / `standing`：默认 **promote_requires_human=true**（见配置）；未确认则停在提案。

## When NOT

| 场景 | 去哪 |
|------|------|
| 业务产品 framing | `cn-product-*` |
| 工具主类未定（CLI/MCP/skill） | `cn-tool-framing` |
| Skill 产品壳定稿 | `cn-skillware-design` / `cn-sw-*` |
| 改代码实现环 / 自治续跑 | `cn-ai-dev-*`（可读本 skill 的路径约定） |
| 定稿合同回归审阅 | `cn-design-doc-review` |
| 玩具单文件 SKILL 脚手架 | 外部 `skill-creator` |
| 「把全仓 README 写成百科」 | 拒收；optimize 反方向 |

## 蒸馏

加深正文 → `meta/skill-distill`，landing 到本目录 `references/`（或本 SKILL 编排闸）。  
过程稿只进 `docs/distill/`，**不**升格为 references。轮次建议见 `docs/distill/README.md`。
