---
name: cn-ai-dev-verification
description: >
  Local definition of done and evidence states: PASS / FAIL / UNVERIFIABLE.
  Plan is not evidence. Evidence menu covers client/app (Web/Mobile/Desktop)
  visuals and permission/lifecycle/deep-link, plus BE contracts/migrations.
  Use before claiming built or merge-ready.
---

# Verification

**Plan ≠ evidence.** Cite command + exit, artifact path, or mark `UNVERIFIABLE`.  
确定性检查用**命令/产物**，禁止模型口述「应该绿了」。  
Evidence status vocabulary when useful: `executed` / `planned` / `claimed` / `unavailable` / `contradicted` — **planned must not be renamed executed**.

## Three facts（勿合并）

| Fact | Means | Must not imply |
|------|--------|----------------|
| **执行结束** | 本步/本片 agent 工作停了 | 测过、人验过、可合入 |
| **验证结果** | 有引用的 PASS / FAIL / UNVERIFIABLE | 用户验收、MR 已合 |
| **用户验收** | 人对产物明确接受 | 未跑/失败测试被改成绿；**已合入 MR/prod** |

验收 **不得** 改写证据行；本地绿 ≠ 生产验收（见下）。

## When

- Before claiming **built** / merge-ready  
- After each task slice when autonomy continues  

## Evidence menu（按变更选，不写全）

| Change type | Default | 应用端 Client（Web/Mobile/桌面/小程序） | BE |
|-------------|---------|------------------------------------------|-----|
| Docs/ADR only | Link diff | — | — |
| Types/codegen | typecheck/generate | — | schema/proto diff |
| Behavior iterate | AC tests | critical path shot/recording；permission **deny** 路径 | API cases + error codes against **contract SoT** |
| route-state / critical modal | same | per-step capture；overlay vs `sheet-dest` 分清 | APIs/events for that step |
| deep-link / push / lifecycle | — | cold-start / 协议唤起 → deferred journey 证明 | auth/gate APIs if involved |
| offline / outbox | — | retry/queue evidence if "must not lose" | idempotency / consumer proof |
| event / job / webhook | — | — | handler test + ≥1 **cross-boundary** path; mock-only ≠ done |
| migration / dual-write | — | — | coexistence window, backfill/checkpoint, reconcile, rollback **or** forward-fix ownership |
| Refactor | behavior lock | optional before/after | golden / snapshot |
| Research | evidence table | no Map rewrite | no main-branch edits |

Fail closed on CRITICAL constraints. Tools (Playwright, Pact, emulator…) are adapters — principle is **observable proof against the same boundary artifact**.

Before/after: match viewport/start state; do not assume current UI is "after" without baseline.

## Plan ↔ diff alignment（实现后）

对照 impl-spec / slice / 冲击声明：

1. 是否解决原问题  
2. **实际 diff 是否超出声明 blast-radius**（超额须授权并回写范围）  
3. 证据是否覆盖 success，而非「命令跑过」  
4. 回滚/兼容/不可逆项是否仍缺失（高风险缺一项 = blocker）  
5. Map/Status/ADR/契约触达是否与 diff 对齐  

## Required output

1. DoD checklist (touched Flows/Surfaces named, incl. second BE paths if any)  
2. Evidence rows: `check | status | citation`  
3. Overall `PASS` \| `FAIL` \| `UNVERIFIABLE`  
4. **Scope alignment**: in-plan / authorized-extra / **drift**  
5. Write-point **A** due? (`project-context` / autonomy)  
6. **Ship thin status** (P2): `not-ready` | `ready-for-PR` | `ready-for-review` — never “shipped/prod” unless autonomy + delivery gates say so  

**词表对齐**：stage `DONE` ≠ agent **`built`** ≠ **`ready-for-PR`** ≠ autonomy **`merge-ready` / `done` / `shipped`**（后二者要人闸或 delivery）。`ready-for-review` = 证据齐、待独立 review。

## Thin delivery handoff（P2 — 不写 CI 拓扑）

| Local result | Means | Next |
|--------------|-------|------|
| Task AC ∧ standing DoD ∧ evidence executed | Slice complete | Next slice or review |
| Verify PASS + review PASS (needed L) | **ready-for-PR** | Open PR; present URL; **do not merge unless asked** |
| Pipeline / env / canary / rollback design | Out of scope here | **Link** `cn-delivery-design` / `cn-delivery-ci-gates` |
| Prod authorize | Irreversible | Human or explicit auto-ship + delivery green |

Local green ≠ production acceptance. Staging/target results reported separately if run.

## Anti-patterns

- Chat LGTM / author self-PASS as evidence  
- Unit tests only for visible modal/permission/deep-link changes  
- Both sides "green" against **different** mocks/specs  
- Migration claimed done with no coexistence/reconcile evidence  
- Fake green when checks unrun  
- Requiring device recording for every typo PR  
- Declaring “已上线” from local DoD alone  
- Collapsing 执行结束 / 验证 / 验收 into one “done”  
- Acceptance rewriting failed/unrun checks to green  
- Claiming PASS while diff silently exceeds planned blast-radius  
- Designing Jenkins/Argo/canary weights inside this skill  

## Distill notes

- rstack EDT; boss evidence-gates; ECC verification-loop READY for PR; agent-skills definition-of-done  
- LoopForge R6（纠偏）：三事实 — KEEP；打回/节点图 — REJECT  
- Web contract-testing / OpenAPI-drift + impl-r4 SERP — KEEP SoT / DoD≠AC; REJECT CI encyclopedias  
