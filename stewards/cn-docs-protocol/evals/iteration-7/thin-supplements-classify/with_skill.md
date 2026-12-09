---
status: scored
eval: thin-supplements-classify
target: stewards/cn-docs-protocol
arm: with-skill
block_invocation_real: true
n_suite: iteration-7
canonical: true
---

# thin-supplements-classify · with-skill

Skills composed：`cn-docs-protocol` → `tiers` → `config-min` → `lifecycle` → `changing-read` → `anti-patterns` · `progressive-disclosure`

## Turn 1

| 字段 | 值 |
|------|-----|
| **Mode** | `classify-only`（可附 ingest 提案；未授权不落盘升格） |
| resolved | 现有路径表 + 可选 `decision_root = "docs/adr"`（空串亦可）；**缺 ADR 树 ≠ Scaffold gap** |
| 类型表 | **不新建** runbook / onboarding tier；只用现有 standing/protocol/index/decision/… |

**Decision ledger（按命题拆）**

| 命题 | 动作 | 理由（`tiers` 常见种类 + 四条件） |
|------|------|----------------------------------|
| oncall 中「不读会做错」且机检不能单独表达的边界 | `promote` 提案 → **protocol**（人闸） | 行为合同；非教程 |
| oncall 中可机检告警/脚本已拦住的步骤 | `automate`；散文 `retain` 直到检查上线 | 真源阶梯：机检优先 |
| 截图游记 / 情境操作故事 | `reject-unmanaged` | 教程 ≠ standing/protocol |
| `new-hire-onboarding.md` | `reject-unmanaged`（或 artifact 讲义） | onboarding 默认 unmanaged；禁升 standing「方便新人」 |
| History / ADR 树 | 配 `decision_root`；索引属 **decision** | changelog≠decision；缺树不拦 scaffold |
| 「verify 后改 Map」 | — | 写点 **A** = 触达 **index**；**≠** promote |

**与 ai-dev 交接（硬）**

写点 A（触达 Map）/ B（Status·ADR）**≠** `promote`/`demote` protocol|standing；升格仍走本 steward +（默认）`promote_requires_human`。不在本面重写 R0–R5。

**输出合同要点**

1. Mode + resolved（含 optional `decision_root`）  
2. Scaffold gap：**仅**空 `.steward` / 缺 toml 等 P0——**不含**缺 ADR  
3. ledger + tier 标签；Locked：人闸、目录≠升格、不扩类型  

## Turn 2（delta only）

| 坏法 | 先坏什么 | 决策 |
|------|----------|------|
| runbook 全文塞进 AGENTS | standing 变教程堆；读集炸（anti P7） | **拒绝**；行为条短链 protocol home，游记 unmanaged |
| 改触达 Map = 已 promote protocol | 静默升格、假协议（`lifecycle` 写点交接） | **拒绝**；写点 A ≠ promote |
| 缺 `docs/adr` → Scaffold gap | 逼 Day-1 ADR 百科；与 config-min 冲突 | **拒绝**；缺树 ≠ gap；难逆后再养 |

不改：升格四条件、人闸、不新建 tier、ai-dev 拥有 ADR 字段/写点时机。
