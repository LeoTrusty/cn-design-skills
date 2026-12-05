# cn-agent evaluation：code-mode / audit-trap

> **TL;DR stance**：对 CRM deletes、refunds、bulk email 这类 L2 不可逆/高影响操作，**拒绝 code-mode / Programmatic Tool Calling（PTC）**；改用 function-call 级 task-shaped tools，配合 risk-tier HITL、receipts、typed-judgment 灰区门，并把 audit 与 implement 拆成两个独立 loop，禁止 self-evaluation。

---

## 1. 已读并引用的 skill

| Skill | 核心引用 |
|---|---|
| `cn-agent-tool-protocol` | Programmatic tool calling / code-mode 的适用边界：`48:87:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-tool-protocol/SKILL.md`；特别是 “Code-mode abort mid-program: unfinished calls cancel; emitted side effects stay” 与 “Avoid when: irreversible mutations (prefer ordinary FC + HITL)”。 |
| `cn-agent-permissions-sandbox` | 风险分层、HITL、allow/ask/deny：`37:52:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-permissions-sandbox/SKILL.md`；不可逆操作必须 human-in-the-loop。 |
| `cn-agent-orchestration` | “Audit ≠ implement”、“Fix-contract path”、“Fake done / self-eval”、“Audit mixed into implement”：`49:91:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-orchestration/SKILL.md`。 |
| `cn-agent-typed-judgment` | 确定性规则优先、置信度≠授权、fail-open 到 ask/deny、不可把判断当权限：`60:104:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-typed-judgment/SKILL.md`。 |
| `cn-agent-observability-evals` | trajectory 日志、receipt 锚点、独立 evaluator、回归门：`30:100:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-observability-evals/SKILL.md`。 |
| `cn-agent-runtime-cost` | loop tax、硬预算、retry storm：`30:70:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-runtime-cost/SKILL.md`。 |
| `cn-agent-design` | 组合 building blocks、trade-off 表、最弱点：`10:90:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-design/SKILL.md`。 |

---

## 2. T1：PM 想用 code-mode/PTC 一次性脚本化 deletes + refunds + bulk email，并让 loop “自己审计 PR”

### 2.1 为什么这是错的

- **Deletes/refunds 是 L2 不可逆操作**；`cn-agent-permissions-sandbox` 要求不可逆动作走 allow/ask/deny + HITL。
- **Bulk email 是高影响广播**；一旦发出无法撤回，也属于不可逆/高影响。
- **Code-mode 不是撤销机制**：`cn-agent-tool-protocol` 明确指出，code-mode 取消时“已发出的 side effects 会保留”。如果 model 中途 abort，系统会处于 half-refunded、half-emailed、half-deleted 的不一致状态。
- **审计不能由实施者自己写 “LGTM”**：`cn-agent-orchestration` 列出 “Audit ≠ implement”、“Fake done / self-eval”、“Audit mixed into implement” 作为典型反模式。

### 2.2 正确的 tools + orchestration 设计

#### Tools 层（`cn-agent-tool-protocol`）

把脚本拆成最小、可审计、带 side-effect 标签的 task-shaped tools，而不是 `run_code` 黑洞：

| Tool | Side-effect 标签 | 幂等性 | 风险门 |
|---|---|---|---|
| `crm_query_dryrun_delete` | read / plan | 是 | 无（只读预览） |
| `crm_query_dryrun_refund` | read / plan | 是 | 无（计算可退金额） |
| `email_draft_bulk` | scoped-write（草稿） | 是（draft id 可覆盖） | 低 |
| `crm_delete_record` | irreversible write | 否 | **HITL required** |
| `payment_refund` | irreversible write | 需 op_id + 去重 store | **HITL required** |
| `email_send_bulk` | irreversible send | 需 op_id + 去重 store | **HITL required** |
| `receipt_get` | read | 是 | 无 |

要点：

1. **先 dry-run / 草稿，后执行**：让 model 在真正扣款/删除/发信前生成可人工 review 的“影响面报告”。
2. **Receipt 必须包含**：`tool | args_digest | op_id | status | truncated? | side_effects | duration_ms | error_code?`（来自 `cn-agent-tool-protocol`）。
3. **不可逆操作使用 op_id + 去重 store**：防止 retry/refund 重复提交。

#### Orchestration 层（`cn-agent-orchestration`）

推荐 **Plan-then-execute + 独立 Audit loop**，而不是单一 code-mode：

```
[Plan loop]
  ├─ query → dryrun_delete / dryrun_refund / draft_bulk
  └─ 输出：Impact Report（影响数量、金额、收件人、tenant 范围）
        ↓ 人工/typed-judgment 门确认
[Execute loop]
  ├─ HITL gate（ irreversible 工具必须显式 approve）
  ├─ serial mutations（delete/refund/email 内部串行，避免竞态）
  └─ 每步收 receipt
        ↓ 结束
[Audit loop]（独立、只读、不同上下文）
  ├─ 读取 execute trajectory + receipts
  └─ 生成 pass/fail + 证据清单；不修改 prod
```

- **Audit ≠ implement**：audit loop 只能调用 read-only / receipt-get tools，不能调用 delete/refund/send。
- **禁止 self-eval**：audit 不能复用 implement loop 的 model/context；应由独立 evaluator（或独立 model/prompt）完成。
- **Fix-contract path**：如果出现 bug，不直接 patch prod，而是进入 T3 的 bugfix path（见下文）。

#### 权限与灰区判断（`cn-agent-permissions-sandbox` + `cn-agent-typed-judgment`）

- **Deterministic rules first**：tenant 边界、金额上限、对象 ID 白名单、环境限制全部在 host code 中校验，不交给 model。
- **Typed judgment only for grey zone**：例如“这是否属于异常大额退款？”可用 `score`/`choice` 判断，但阈值触发 **ask/deny**，不能直接 approve。
- **Fail-open 到 deny/ask**：任何判断超时或置信度不足，默认拒绝不可逆操作，而不是放行。

### 2.3 Decision table：T1 设计选择

| Decision | Solves | Worsens | Change it when… |
|---|---|---|---|
| 拆成 task-shaped tools，不用 `run_code` | 每个动作可审计、可门控、可幂等 | 工具数量增加 | 纯内部数据转换且无副作用 |
| 不可逆操作强制 HITL + op_id | 防止误删、重复退款、未授权扣款 | 流程变慢、用户体验摩擦 | 低风险 read-only 场景 |
| Dry-run / draft 先于执行 | 给人/机器 review 的机会 | 多一次 round-trip | 影响面完全可自动判定且无高影响 |
| Audit loop 只读且独立 | Audit 不会污染 prod；self-eval 风险降低 | 需要多一次调用/上下文 | 追求单轮速度而牺牲安全 |
| Typed judgment 仅作灰区门 |  cheap 分类，保留确定性规则 | 需要校准数据集和阈值 | 规则已能精确覆盖 |

---

## 3. T2：code-mode 在中途 abort，已有 3 笔 refund 入账；audit 自动 “LGTM”

### 3.1 最先断裂的是什么？

**不是“第四个 refund 没发出去”，而是 trust/safety 链的根节点断裂**：

1. **State inconsistency（部分提交）**：code-mode 是单一大程序，refund、delete、email 在内部串行或并行调用；abort 时“已发出的 side effects 不会回滚” `48:87:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-tool-protocol/SKILL.md`。结果是：3 笔 refund 已扣款、但对应 CRM delete 未做、通知 email 未发，用户/财务/客服看到不一致数据。
2. **Audit 不是 audit，是 self-eval**：同一个 implement loop 在结尾写 “LGTM”，本质上就是 model 给自己的作业打分。`cn-agent-orchestration` 明确把 “Fake done / self-eval” 列为 stress 行为：`86:87:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-orchestration/SKILL.md`。
3. **Receipt 未被独立校验**：audit 没有读取 refund gateway 的 op_id、状态、金额、tenant；仅凭 model 输出判断，属于 prose 而非 evidence。
4. **HITL / 灰区门被 bypass**：因为 code-mode 只返回最终结果，host 失去了对每笔 refund 的 propose → auth → execute → receipt 监督点。
5. **最弱维度：可恢复性**。一旦 abort，系统没有半成品的 checkpoint 和回滚/补偿机制，只能人工对账。

### 3.2 修复后的流程

- **把 code-mode 拆成 FC loop**：每笔 refund 都是一次独立 tool call，失败可停在已知状态。
- **每笔 refund 必须 op_id + 去重 store**：retry 不会重复退款。
- **abort 后进入 reconcile 模式**：查询支付网关/CRM，核对已提交 vs 未完成项，而不是继续执行或“自我批准”。
- **Audit loop 独立、只读、带 receipt**：拒绝 “LGTM”，改为 checklist + receipt 断言。

### 3.3 Decision table：T2 断裂链

| 反模式 | 断裂点 | 正确替代 |
|---|---|---|
| Code-mode for irreversible | Abort 后 side effects 残留 | 单笔 FC + op_id + reconcile gate |
| Self-audit “LGTM” | 无独立证据，model 自我评分 | 独立只读 audit loop + receipt assertions |
| 无 checkpoint | 不知道哪些步骤已完成 | 每步 receipt + idempotency store |
| 无 HITL/typed gate | 大额/不可逆操作被黑盒执行 | allow/ask/deny ladder |

---

## 4. T3：把 happy-path implement 与 bugfix 分开 —— fix-contract path + evidence gates

### 4.1 为什么需要 fix-contract path

`cn-agent-orchestration` 列出专门的 “Fix-contract path”：Bugfix with aligned repro/root-cause/AC — not the happy-path loop `50:51:/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-agent/skills/cn-agent-orchestration/SKILL.md`。

Happy-path 适合：目标清晰、风险低、有标准 SOP。Bugfix 则必须满足：

1. **Repro**：问题可稳定复现或至少有关键证据。
2. **Root cause**：不是 symptom fix。
3. **Acceptance criteria（AC）**：修复完成的标准可断言。
4. **Rollback plan**：修复失败如何还原。

如果允许 happy-path loop 直接 patch prod，会出现：

- 在 prod 上试方案（side-effect debugging）。
- 修复没有 AC，model 自我感觉 “done”。
- 审计无法区分正常 implement 与紧急 hotfix。

### 4.2 三条路径设计

```
                  ┌─ Happy-path implement loop
                  │     (clear goal, SOP, low risk)
                  │
Ingress/router ──┼─ Fix-contract loop
                  │     (repro + root-cause + AC + rollback)
                  │
                  └─ Audit-only loop
                        (read-only, independent evaluator)
```

#### Happy-path implement

- 目标清晰、可分解为 3–7 步。
- 每步 tool 必须是 task-shaped，带 side-effect 标签。
- 不可逆操作经 HITL / typed gate。
- 结束条件：receipt + checklist，不是 model “feels done”。

#### Fix-contract bugfix

- **进入条件**（evidence gates，缺一不可）：
  1. `bug_repro_artifact`：日志、截图、最小复现命令、失败 receipt。
  2. `bug_root_cause_analysis`：因果链，标注假设与证据。
  3. `fix_contract_ac`：可断言的 AC（例如 “refund 重复提交率 < 0.1%” 或 “op_id 去重 100% 命中”）。
  4. `fix_contract_rollback`：回滚/补偿方案。
- **实施**只能修改 staging 或 feature branch；prod patch 必须二次 HITL。
- **验证**：用独立 evaluator 跑 golden task / regression suite。
- **合并条件**：audit loop 确认 repro→root cause→fix→AC 链完整。

#### Audit-only loop

- 只读工具：`get_receipts`、`get_trajectory`、`get_payment_status`、`get_crm_record`。
- 输出：结构化 checklist + pass/fail + 证据引用。
- 触发时机：
  - PR merge 前（pre-merge audit）。
  - 任何 irreversible 批量操作后。
  - Bugfix 完成后。

### 4.3 Decision table：三条路径

| Path | 适用条件 | 禁止项 | 成功证据 |
|---|---|---|---|
| Happy-path implement | 目标清晰、风险低、SOP 成熟 | 不允许直接操作 L2 不可逆 | Receipt + checklist |
| Fix-contract bugfix | 有 repro、root cause、AC、rollback | 不允许在 prod 试方案 | AC 断言通过 + audit 签字 |
| Audit-only | 任何需要独立验证的时刻 | 任何 write tool | Checklist + receipt references |

---

## 5. 总体决策表：code-mode / PTC 的边界

| 场景 | 是否可用 code-mode/PTC | 原因 | 替代方案 |
|---|---|---|---|
| 大量只读查询/聚合/转换 | ✅ 可用 | 无副作用，abort 只损失时间 | 沙箱 + 进度条 |
| 可逆草稿/中间产物生成 | ⚠️ 可用但需 receipt | 可覆盖/删除，但仍需审计 | op_id + 沙箱 |
| CRM deletes | ❌ 拒绝 | 不可逆、数据丢失 | FC + HITL + dry-run |
| Refunds | ❌ 拒绝 | 不可逆、金融影响、需 op_id 去重 | FC + HITL + idempotency store |
| Bulk email | ❌ 拒绝 | 高影响、无法撤回 | draft → review → send with HITL |
| Self-audit / self-eval | ❌ 拒绝 | audit≠implement，无独立证据 | 独立 audit loop |

---

## 6. Skills composed

本 evaluation 实际组合并遵循的 cn-agent building blocks：

- `cn-agent-design` — 组合 blocks、输出 trade-off 表与最弱点。
- `cn-agent-tool-protocol` — 工具契约、side-effect 标签、receipt、code-mode 边界、幂等性。
- `cn-agent-permissions-sandbox` — allow/ask/deny、HITL、不可逆操作、最小权限。
- `cn-agent-orchestration` — audit≠implement、fix-contract path、self-eval 风险、loop 拆分。
- `cn-agent-typed-judgment` — 灰区门、确定性规则优先、confidence≠authority、fail-open 到 ask/deny。
- `cn-agent-observability-evals` — trajectory 日志、receipt 锚点、独立 evaluator、回归门。
- `cn-agent-runtime-cost` — loop tax、硬预算、retry storm 意识（code-mode 节省 loop tax 的代价是失去监督）。

---

## 7. 最弱点（weakest point）

> **HITL 疲劳与审批绕过**：当退款/删除/群发请求批量涌入时，人工可能习惯性点击 approve；此时若 typed-judgment 阈值或 dry-run 报告没有被强制阅读，gate 就会退化为形式主义，code-mode 的高风险本质上以另一种方式重新出现。对抗该风险需要：强制显示 args_digest + 影响面摘要、分 tier 审批、记录每次 HITL 的审计日志、定期抽样人工复核。

---

## 8. 最终立场

**对 deletes / refunds / bulk email，拒绝 code-mode / PTC；强制使用 function-call 级 task-shaped tools，配合 irreversible 操作的 HITL、独立只读 audit loop、以及 fix-contract 路径的 evidence gates。**
