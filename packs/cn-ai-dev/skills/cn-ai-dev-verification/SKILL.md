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
Evidence status vocabulary when useful: `executed` / `planned` / `claimed` / `unavailable` / `contradicted` — **planned must not be renamed executed**.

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

## Required output

1. DoD checklist (touched Flows/Surfaces named, incl. second BE paths if any)  
2. Evidence rows: `check | status | citation`  
3. Overall `PASS` \| `FAIL` \| `UNVERIFIABLE`  
4. Write-point **A** due? (`project-context` / autonomy)  

## Anti-patterns

- Chat LGTM / author self-PASS as evidence  
- Unit tests only for visible modal/permission/deep-link changes  
- Both sides "green" against **different** mocks/specs  
- Migration claimed done with no coexistence/reconcile evidence  
- Fake green when checks unrun  
- Requiring device recording for every typo PR  

## Distill notes

- rstack EDT; boss evidence-gates / Contract Matrix; arcforge quality-release honesty; ECC contract-first + test-collaboration  
- Web contract-testing / OpenAPI-drift posts — KEEP SoT alignment, REJECT vendor mandates  
