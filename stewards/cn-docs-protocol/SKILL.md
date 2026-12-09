---
name: cn-docs-protocol
description: >
  Steward managed docs for AI-coding repos: classify tiers, ingest human drafts,
  promote/align/optimize protocol surfaces, enforce budgets and progressive
  disclosure, govern target-repo term-canon admission, resolve minimal path
  config (standing/protocol/review/map/artifact/generated/term-canon/decision_root),
  classify common kinds (runbook/onboarding/changelog) without new tiers, run
  Tier1 checkers (scaffold gap / budgets). Use for docs governance, review-root
  config, glossary/term admission, or "should this md be protocol". Do NOT use
  for domain architecture (cn-*-design), business JTBD (cn-product), or skill
  shell design (cn-skillware-design). Explicit when maintaining repo docs policy.
---

# Docs protocol（steward）

统一 **受管 md 的写入 / 升格 / 预算 / 路径配置**，并用 **Tier1 脚本否决假完成**。  
成功标准是读集变小、假完成与双写变少——不是文档变多。

**不是** `cn-skillware-design`（skill 产品壳定稿）；**不是** `cn-ai-dev` 实现环正文（ai-dev **消费**读点与可配目录）。

## First action

1. 读本文件；按需打开 `references/`（**一层**，勿嵌套）。
2. 若问的是业务 JTBD / 付费 → **转** `cn-product-design`。
3. 若问的是 skill 产品壳 Surface/overlay/Host → **转** `cn-skillware-design`（可先经 `cn-tool-framing`）。
4. 若只是改业务代码且协议面已够 → **转** `cn-ai-dev-design`（本 skill 不抢实现环）。

## 短环（自有，不套家族 REASONING-LOOP）

```text
resolve config → scaffold-gap check(脚本) → mode → classify/ledger
  → write|reject → budget check(脚本) → stop
```

| 步 | 读 / 跑 | 产出 |
|----|---------|------|
| 0 配置 | `references/config-min.md` · `scripts/resolve_docs_config.py` | 路径表；**空 `.steward/` / 缺 toml → Scaffold gap**（禁静默 default OK） |
| 0b P0 | `scripts/check_scaffold_p0.py`（scaffold / 乱仓首轮必跑） | 红则不得标 scaffold done |
| 1 模式 | `references/modes.md` | scaffold \| ingest \| promote \| align \| optimize \| classify-only |
| 2 分层 | `references/tiers.md`（术语词见 `surface-terms.md`） | tier 标签 + 升格四条件 |
| 3 生命周期 | `references/lifecycle.md` | bootstrap 只 P0；optimize 以变少为准 |
| 4 图策略 | `references/diagram-policy.md` | 定向可薄 protocol；大图默认不升 standing |
| 5 预算/渐进 | `references/budgets.md` · `progressive-disclosure.md` · `scripts/verify_doc_budgets.py` | 超限 → relocate/condense；**红不得标 optimize done** |
| 6 读集 | `references/changing-read.md` | Changing→Read 补丁；pack 公开面与仓 protocol **分表** |
| 6b 术语 | `references/term-canon.md`（涉命名/词表时） | 准入/拒收；standing 禁贴全表 |
| 闸 | `references/anti-patterns.md` · `references/checkers.md` | A–G + Determinism |

## 输入（可很轻）

- 模式（或从意图推断）：scaffold / ingest / promote / align / optimize
- 目标仓根；可选配置文件路径（见 `config-min`）
- 人手草稿路径或粘贴（ingest）
- 改动类型 / 意图（consume|maintain|edit）/ 脏路径（align、changing-read）

轻提示：`docs/scenarios.md`。机检入口：`scripts/README.md`。

## 输出合同（最小）

1. **Mode** + **resolved config**（路径表；标注 file vs defaults）  
2. **Scaffold gap**（缺哪些 P0；有则先提案/落盘，禁假装已 scaffold）  
3. **Checker report**（跑了哪些脚本、exit；红 → 对应 mode **未完成**）  
4. **Decision ledger**（每条事实）：`retain | rewrite | relocate | generate | reject-unmanaged | automate | promote | demote` + 理由  
5. **Tier 标签**（standing / protocol / index / generated / decision / artifact / unmanaged）  
6. **落盘计划或 diff 摘要**（只动受管路径；未升格不进默认读集）  
7. **Budget 报告**（超限项 + 处理；有脚本则以脚本为准）  
8. 可选：**Read map 补丁**（Changing → Read）  
9. **Locked / open / non-goals**（配置键是否新增须过「earns a setting」）

升格 `protocol` / `standing`：默认 **promote_requires_human=true**；未确认则停在提案。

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
