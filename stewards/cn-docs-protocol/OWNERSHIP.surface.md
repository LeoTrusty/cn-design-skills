# cn-docs-protocol ownership（steward surface）

| Concern | Owner |
|---------|--------|
| Orchestration / 短环 / 模式 | `cn-docs-protocol`（本 SKILL） |
| Tier 与升格四条件；常见种类→tier（runbook/onboarding/changelog，不扩类型） | `references/tiers.md` |
| 最小路径配置（含 optional `decision_root`、`research_globs`、多文件 standing） | `references/config-min.md` |
| scaffold→promote→align/optimize；ai-dev 写点 A/B/C 交接 | `references/lifecycle.md` |
| 字数/行预算与涨顶流程 | `references/budgets.md` |
| 五层披露 / standing 准入 / JIT 边界（非宿主 compaction） | `references/progressive-disclosure.md` |
| 架构图是否升格 | `references/diagram-policy.md` |
| Changing→Read / consume·maintain·edit / read when | `references/changing-read.md` |
| 模式定义 | `references/modes.md` |
| 反模式 / 边界闸 | `references/anti-patterns.md` |
| 目标仓规范术语（准入/拒收/防膨胀；非词条库） | `references/term-canon.md` |
| 本 steward 规范词 | `references/surface-terms.md` |
| Tier1 checkers / Determinism 表 | `references/checkers.md` · `scripts/` |

## Link out（不深写）

| Need | Link |
|------|------|
| 实现环读点 R0–R5、写点 A/B/C、瘦 Map 写法 | `cn-ai-dev-project-context` · `cn-ai-dev-autonomy-contract`（**消费**本面路径与 Read map；写点≠promote） |
| ADR 字段 / decision ladder | `cn-ai-dev-decision-docs`（本面只定 `decision_root` 与 decision tier） |
| 域 pack 公开调用面正文（如 skillware scenarios） | 各 `packs/cn-*`；本面只定「算不算 protocol / 如何升格」 |
| Skill 产品壳三分 / overlay 键设计 | `cn-sw-config-overlay`（可借鉴「键即承诺」；不跑全套 skillware-design） |
| 假完成否决 / 校验分层（借鉴，不抄全壳） | `cn-sw-determinism-boundary` · `cn-sw-verification-stack` |
| 工具主类 framing | `cn-tool-framing` |
| 业务 JTBD | `cn-product-*` |
| 定稿合同审阅 | `cn-design-doc-review` |
| 蒸馏 / 评测机器 | `cn-skill-distill` · `cn-skill-evals` |

## Distill landing

ACCEPT → `stewards/cn-docs-protocol/references/<file>.md`（或 SKILL 编排闸）。  
过程 → `docs/distill/` only。  
**禁止**蒸进 `cn-ai-dev` 正文当文档百科；**禁止**蒸进各域 pack 抢仓库级治理闸。
