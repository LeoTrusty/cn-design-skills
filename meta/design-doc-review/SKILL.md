---
name: cn-design-doc-review
description: >
  Maintainer / QA: review a pack docs/design (or design reply) against the family
  orchestrator contract plus a pack-local overlay, and against a prior settled
  baseline. Catch missing required sections, silent decision flips, and
  attention-loss regressions. Do NOT use as the primary product-design loop —
  that is cn-*-design. Explicit invocation when the user asks to review, diff,
  纠正, or audit a design doc.
---

# Design doc review（定稿合同回归）

对照 **家族编排合同** + **该 pack 的审阅叠加（overlay）** + **上一版 settled 基线**，审一份设计定稿（或当轮设计回复）。默认 **只出审阅报告**；用户明确说「按审阅改文档 / 改 skill」再落地。

## 分层（保证以后加新域仍通用）

| 层 | 放哪 | 写什么 | 谁改 |
|----|------|--------|------|
| **Family core** | 本文件 + `REASONING-LOOP` / `DESIGN-CONTRACT` | 域无关：Clarify/Quantify/Trade-offs/Stress/Pivot/Weakest/Settled 守恒/delta 工艺 | 家族维护 |
| **Pack overlay** | `packs/<pack>/meta/design-doc-review.overlay.md` | 该域 Compose 硬闸、决策热点轴、失智启发式、Skills 前缀 | 该 pack 维护 |
| **Project doc** | `packs/<pack>/docs/design/*` | 被审对象；**不**把项目正解写回 core | 产品设计会话 |

**加新 pack / 新技术栈：** 复制 overlay 模板 → 填本域闸与热点轴 → 无需改本 SKILL 的核心步骤。缺 overlay = 只跑 Family core，并在报告标 `overlay-missing`（Warn，不假装审过域特化项）。

先读：

1. `meta/REASONING-LOOP.md`
2. `meta/DESIGN-CONTRACT.md` → Orchestrator 产出合同
3. `meta/TRADEOFF-FRAMEWORK.md`
4. **`packs/<pack>/meta/design-doc-review.overlay.md`**（若存在）
5. 该 pack `cn-*-design` Answer contract（核对硬闸名；勿用积木长文替代合同）

**不是** `cn-*-design` 替代品；**不是** `cn-skill-distill`。本 skill 审 **产出物**；合同缺口建议回写 meta/orchestrator 或 overlay，积木长文走 distill。

## 输入

**必填（其一）：** 设计文档路径，或粘贴的设计正文。

| 旋钮 | 默认 |
|------|------|
| Prior | `git show HEAD:<path>`；或用户指定旧版 |
| Pack | 从路径 / `Skills composed` 前缀推断 |
| Overlay | `packs/<pack>/meta/design-doc-review.overlay.md` |
| 自动改文档 / skill | **no** |
| Git commit | 除非用户明确要求，否则不做 |

无 prior → 只做完备性审，不做 Decision delta。

## 方法步骤

### 1. 锁定对象、pack、基线

- 确认 `status`、pack、**加载 overlay**（或记 `overlay-missing`）。
- `git diff` + 读 Prior/New；勿凭记忆对比。

### 2A. Family core 完备性闸（域无关；对 New）

任一 Required 缺失 = **合同失败**。细则以 `REASONING-LOOP`「强制产出章节」为准。

| 检查项 | Pass 标准 | 典型失败 |
|--------|-----------|----------|
| Clarify 假设 + **具名 out-of-scope** | ≥3 具名排除，或显式 YAGNI + 已拒方案 | 口头禅 / 消失 |
| MVP（2–4）+ 失败路径 | 每条核心旅程有失败/拒绝/降级（或 N/A）；**不绑「屏幕」一词**（API/agent 用旅程/用例） | 只快乐路径 |
| Quantify **数字表** | 带单位 + 假设；**具体量纲读 overlay / 该域 quantify 表**；相对默认门的收紧/放宽有据或标「初值待测」 | 「要快」；无来源假精确 |
| Trade-offs **Decision 表** | solves / worsens / **可观测** change-when；开放式宜有 Pass-1 决策锁 | 利弊散文；边写边翻 |
| **Stress 表** | 故障 × 缓解；≥5 或关键依赖全覆盖；与 Pivot 分节 | 被 Weakest 顶替；与 Pivot 糊一段 |
| **Pivot 列表** | ≥3：信号 → 只重画范围；独立于 Stress | 「看情况」/整段无 |
| Weakest + Skills composed | 诚实短板；**优先钉 Clarify/Quantify 张力**；真实 invoke 列表 | 营销句；显著性挤掉已声明冲突 |
| Decision delta* | settled 修订必有；**残壳 settled** 须先 A 恢复 / B greenfield（见 `REASONING-LOOP`） | 盲重写；假「先前无决策→add」 |

\* settled 修订时强制。残壳却保持 settled 并 cheapest 全文填 = **合同失败**（`settled-blind-rewrite`）。

**禁止**在 core 表里写死某栈专有物（BFF、SKU、SSR、WebView、MCP…）——那些只进 overlay。

### 2B. Pack overlay 闸（域特化）

打开 overlay，逐项勾其 **Compose / 硬闸 / 热点决策轴**。  
overlay 项失败 = 合同失败（与 core 同级），报告中标注来源 `overlay:<pack>`。

若 `overlay-missing`：跳过 2B，Verdict 不得声称「域特化 Pass」。

### 3. Decision delta（有 Prior 时必做）

工艺（通用）：

| Decision | Prior | New | Trigger evidence | Action | 裁决 |
|----------|-------|-----|------------------|--------|------|
| … | … | … | 命中 / **未命中** / 无 prior 行 | keep / change / drop / add | OK / **REGRESS** / IMPROVE |

- **REGRESS：** 变弱且 trigger 未命中（或 prior 决策被静默删除）。
- **IMPROVE：** 合同增强或 trigger 成立。
- **OK：** keep 或无语义损失的改写。
- 「Prefer cheapest」不能为未命中触发的 change/drop 辩护。

**扫哪些 Decision：** 先扫 overlay 的 **Hot decision axes**；再扫两版 Decision 表里其余重大行。禁止只用 frontend 轴（BFF/SEO/MF）审 backend/agent。

### 4. 失智 / 内损扫描

**Family（通用启发式）：**

| 类 | 含义 |
|----|------|
| 术语自相矛盾 | 同一文档内定义冲突 |
| 接口/键/身份不对齐 | 两处同一概念不同标识且无映射 |
| 双路径未消歧 | 两个机制都能完成同一职责却未规定何时用谁 |
| Weakest 与正文对着干 | 短板声明与砍掉的缓解手段矛盾 |
| Weakest 丢掉已声明张力 | Clarify/Quantify 已写冲突，Weakest 只追本轮新热点 |
| 强制块被摘要顶替 | Stress←Weakest；Pivot←「以后再说」；Stress∥Pivot 糊一段 |
| 残壳假连续 | settled + 正文缺 Compose/Decision 等却「补全」+ 假 delta |

**Pack：** 另执行 overlay 的 **Inconsistency heuristics**（可空）。

### 5. 根因归类（家族通用标签）

| 标签 | 含义 |
|------|------|
| `contract-gap` | 家族合同或 **overlay** 未强制该块 |
| `attention-loss` | 有要求但单回合摘要掉 |
| `settled-blind-rewrite` | 无 delta / 无 trigger 全文重写；残壳 settled 假连续 |
| `salience-bias` | 新热点写满、邻域变弱（含 Weakest 挤掉 Clarify 张力） |
| `cheapest-override` | cheapest 覆盖未触发 settled 决策 |
| `fake-precision` | Quantify 无据收紧/放宽数字 |
| `doc-inconsistency` | 纯文档自相矛盾 |
| `overlay-missing` | 新域未建 overlay，域闸未跑 |

### 6. 输出报告

```markdown
## Verdict
合同 Pass/Fail；overlay 用了哪个；REGRESS 条数。

## Overlay
`packs/<pack>/meta/design-doc-review.overlay.md` | missing

## 合同完备性（core）
| 检查项 | Pass/Fail | 笔记 |

## 合同完备性（overlay）
| 检查项 | Pass/Fail | 笔记 |

## Decision delta
| Decision | Prior | New | Trigger | Action | 裁决 |

## 更好 / 更坏 / 失智
…

## 根因
…

## 建议下一步（默认不执行）
…
```

### 7. 纠正落地（仅用户明确授权）

| 授权 | 允许 |
|------|------|
| 改文档 | patch 定稿；Settled 守恒 + delta |
| 改家族合同 | `meta/REASONING-LOOP` / `DESIGN-CONTRACT` / 本 SKILL **core** |
| 改域闸 | **`packs/<pack>/meta/design-doc-review.overlay.md`** 或该 pack `cn-*-design` |
| 改积木长文 | 转 `cn-skill-distill` |

项目特有正解 → 只进定稿或 overlay 的「审什么」，**禁止**写进 Family core 当默认架构。

## 新 pack Overlay 模板

在 `packs/<new-pack>/meta/design-doc-review.overlay.md` 最小应包含：

```markdown
# design-doc-review overlay — <pack>

## Quantify dimensions
（该域数字表量纲，对齐 REASONING-LOOP 各域量化表）

## Compose gates
| 检查项 | Pass 标准 | 典型失败 | When required |

## Hot decision axes
（做 delta 时优先对比的决策轴；5–12 条）

## Inconsistency heuristics
（可选）

## Skills composed prefix
`cn-<…>-*`
```

现有 overlay：`cn-frontend` / `cn-mobile` / `cn-agent` / `cn-backend` / `cn-delivery` / `cn-product` / `cn-ai-dev` 各一份（同路径）。

## Dos and don'ts

**Do：** core 保持域无关；域差异进 overlay；delta 轴从 overlay 读。  
**Don't：** 在 core 写死 BFF/SSR/WebView/MCP；用本 skill 代替设计编排；无授权改文件；接受 Weakest=Stress。

## 与兄弟协议

| 协议 | 关系 |
|------|------|
| `cn-*-design` | 产出被审对象 |
| pack `design-doc-review.overlay.md` | 域特化评分卡 |
| `cn-skill-distill` | 改积木；本 skill 可建议不代劳 |
| `cn-skill-evals` | 蒸馏落地后更新 evals + with/base 打分；与本 skill 审定稿正交 |
| `REASONING-LOOP` / `DESIGN-CONTRACT` | 家族评分标准 |

## References

- `meta/REASONING-LOOP.md`
- `meta/DESIGN-CONTRACT.md`
- `meta/TRADEOFF-FRAMEWORK.md`
- `meta/skill-distill/SKILL.md`
- `meta/design-doc-review/README.md`
