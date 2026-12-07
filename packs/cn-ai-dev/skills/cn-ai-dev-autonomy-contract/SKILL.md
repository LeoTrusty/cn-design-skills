---
name: cn-ai-dev-autonomy-contract
description: >
  Define how far the agent may run without humans: continue/stop points,
  irreversible action confirms, retry budget, named waivers, and status
  vocabulary (DONE / NEEDS_CONTEXT / BLOCKED / …). Use for high-autonomy
  AI engineering runs and proposal→ship pipelines.
---

# Autonomy contract

Goal: **most mechanical flow by AI; humans at sparse gates** — not zero-human prod.

## When

- User wants long continue / "你自己跑完" / proposal→ship  
- Multi-stage recipes from `cn-ai-dev-change-router`  
- Risk of silent quality drops or irreversible actions  

## Defaults

| Rule | Default |
|------|---------|
| Stage vs pipeline | **Stop after current stage** unless user said continue / full pipeline |
| Author grading | **Forbidden** — script/check + independent review before continue |
| Irreversible actions | **Confirm** (prod deploy, delete data, public expose, force-push, paid API blast) |
| Reversible actions | Autonomous within recipe |
| Retry / revision | Cap **2** repair loops, then stop with evidence |
| Waiver | **Named** human waive; does not rewrite evidence facts |
| `built` vs `done` | Agent may mark **built**; **done/shipped** needs human or explicit auto-ship policy |
| Doc write-back | After verify PASS, refresh **touched Flow** Map rows only (write-point A) |
| Over-documentation | No anchor → no new Map sentence; untouched Flows → no rewrite |
| Quality bar | **禁静默降 CONSTRAINTS**：新增 `@ts-ignore`/eslint-disable、skip/删测、抽掉断言、空 stub 当绿、下调阈值 — 须命名 waive 或修回 |
| In-flight doubt | 非平凡决策站稳前：`CLAIM → EXTRACT(artifact+contract) → FALSIFY → RECONCILE`（≠合并审）；审方**不收 CLAIM 结论** |

## Self-maintain write points（防飘文档何时写）

| Point | When | Writes | Forbidden |
|-------|------|--------|-----------|
| **A** | Verify PASS and behavior/contract/surface changed | Touched Flow Map surfaces + anchors | Whole-repo Map rewrite |
| **B** | Review PASS / promote decision | Status; ADR if hard-to-reverse | Dumping impl detail into ADR |
| **C** | Explicit policy change | Constitution one-liners | Feature essays in AGENTS |
| **Align** | Drift red or scheduled beachhead scan | Drift table → patch Map | Fantasy PRD |

Code/contracts remain SoT; Map is derived index. See `cn-ai-dev-project-context`.

## Self-maintain read / align points（防飘文档何时读、谁对齐）

写入 ≠ 读取。读方是**干活环**；没有单独「文档管理员」积木。

| Point | When | Owner skill | Must do | Block continue if… |
|-------|------|-------------|---------|---------------------|
| **R0** | 变更开场（router 之后） | `cn-ai-dev-project-context` | 读 Constitution + 相关 Flow Map + Status | 缺 beachhead / 关键锚点失效且未转 align |
| **R1** | 怀疑文档↔代码漂移，或 Map 空/过时 | `cn-ai-dev-brownfield-align` | 以代码为准出漂移表；建议触达写回 | 仍用过时散文当 SoT |
| **R2** | 每个 task slice / impl 前 | `cn-ai-dev-impl-loop`（+ slice） | 只打开本片触及的 surface 行 + 契约 SoT | 对不上还不 align / 不停 |
| **R3** | Verify 前 | `cn-ai-dev-verification` | DoD 按 Map 表面与第二路径列清单 | Map 漏 critical 路径却宣称 PASS |
| **R4** | Review 前/中 | `cn-ai-dev-code-review` | 核表面覆盖 + 是否同一契约 SoT | L2+ 未考虑应用端↔BE / 第二路径 |
| **R5** | 高自治续跑门槛 | `cn-ai-dev-autonomy-contract` | 确认 R0（必要 R1）已做；锚点/机检非红 | `NEEDS_CONTEXT`、锚点红、未读上下文 |

对称环：`R0[/R1] → R2 → R3 → 写点 A → R4 → 写点 B`。  
读方**禁止**顺手全仓重写 Map；写回仍只走写点 A/B/C/Align。

## Status vocabulary (subagent / stage)

| Status | Meaning |
|--------|---------|
| `DONE` | Stage contract met + evidence attached |
| `DONE_WITH_CONCERNS` | Met with residual risks listed |
| `NEEDS_CONTEXT` | Missing input; list questions |
| `BLOCKED` | External blocker |
| `REVISION_NEEDED` | Failed verify/review; within retry cap |
| `WAITING` | 等用户下一句/指引 — **不是** 审批门禁已过 |

**`WAITING` ≠ human-gate PASS。** 停着聊天 ≠ 验收通过；门禁须显式放行（或具名 waive）。  
会话续跑用已有 stop / retry / `NEEDS_CONTEXT` — **不**引入工作流「打回上游节点」引擎语义（→ agent-loop 产品，非本 skill）。

三事实（执行结束 / 验证 / 验收）见 `cn-ai-dev-verification`；本合同不把三者揉成一个 `done`。

## Quantify (autonomy budget)

| Dimension | What to fill | Notes |
|-----------|--------------|-------|
| Human-gate count | Number + names of gates | Ambiguity / irreversible / acceptance / waive |
| Retry cap | Integer (default 2) | No silent raise |
| Evidence level | none / local / review / release | Release ⇒ link delivery |
| Blast-radius class | file / package / service / multi-repo | Higher ⇒ more gates |
| Review level | L0–Ln (see `cn-ai-dev-code-review`) | No silent downgrade |
| Irreversible list | Concrete actions in this run | Empty list must be explicit |
| Stop-after | Stage name | Default = end of current stage |

## Options

| Option | Use when | Avoid when |
|--------|----------|------------|
| **Proposal-only** | Alignment first | User expects merged code |
| **Continue to built** | Clear AC + reversible | Prod ship implied |
| **Continue to merge-ready** | Verify+review green | Skipping review |
| **Auto-ship** (rare) | Explicit policy + delivery gates green | Default hobby runs |

## Required output

1. Autonomy budget table (above)  
2. Gate checklist (pass/fail/pending)  
3. Irreversible confirm prompts (exact wording)  
4. Waiver log template (who / what / why / expiry)  
5. Stop condition list (honest report — no fake success)  
6. Write-point plan (A/B/C/Align/none) for this run  
7. Read/align-point plan (R0–R5 hit or N/A) for this run  

## Stress / failure modes

| Failure | Mitigation |
|---------|------------|
| Agent raises retry cap quietly | Hard cap in contract; stop + report |
| "Tests look fine" without commands | Evidence must cite command + exit or mark UNVERIFIABLE |
| Prod deploy as "just finishing" | Irreversible gate; link `cn-delivery-*` |
| Human flooded with questions | Batch only **blocking** NEEDS_CONTEXT |
| Waiver used to hide red evidence | Waiver ≠ evidence rewrite |
| Doc novel after every PR | Enforce write-point A scope + code-first ladder |
| Skip R0 and code from chat memory | Hard require project-context before impl |
| Downgrade L3 money path to L0 | Level raise rules hard |
| Quiet bar-drop to get green | Diff watch + named waive only |
| Standing claim without doubt | Force CLAIM/falsify on non-trivial |

### Non-trivial → doubt（飞行中，≠ `/review`）

触发：跨模块边界、类型系统验不了的性质、不可逆 blast、或自信断言「安全/可扩展/符合 spec」。  
机械改名/格式化/明确用户指令 → 跳过。  
循环封顶（默认与 retry 共用预算）；**REJECT** 强制双模型议会 / 嵌套 persona 召唤。

## Anti-patterns

- Full autopilot to production with no irreversible list  
- Author self-PASS on review  
- Treating chat "LGTM" as verify evidence  
- Continuing after BLOCKED without new input  
- Treating `WAITING` as approval / acceptance  
- Silent CONSTRAINTS weaken to pass CI  
- Encoding Boss/ECC/LoopForge runtimes or rewind DAG as required dependency  
- Maintaining dual prose when OpenAPI/tests already express the fact  

## Distill notes

- Boss continuation-chain / verifier / never-block-on-human-for-reversible;
  rstack bounded greploop honesty; BMAD built≠done; ArcForge AI score ≠ approval;
  ECC living-docs update triggers; agent-skills doubt + constraint bar — **KEEP**.  
- LoopForge R6：waiting≠门禁 — KEEP；打回/人闸三动作菜单 — **REJECT**.  
- **REJECT** vendor control planes, mandatory dual-model councils, token-card vanity.
