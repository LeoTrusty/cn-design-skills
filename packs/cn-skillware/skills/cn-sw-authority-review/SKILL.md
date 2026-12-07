---
name: cn-sw-authority-review
description: >
  This skill should be used when designing skillware authority: author must not
  self-grade, independent verifier after checker green, fix-round caps, adversarial
  lenses, and whether a subagent is justified. Use whenever this concern is
  active, even if they do not name `cn-sw-authority-review`.
---

# Authority and review

Own **who may declare quality** after deterministic checkers pass.
Default: **author ≠ sole verifier**. Subagent is optional, not the default surface.

## When to reach for this

- Pipeline claims approved / verified / ready.  
- Debating subagents vs second skill pass.  
- Adversarial / multi-lens review.  
- Fix-round policy when verifier rejects.

## When NOT to

- Structure/schema checks → `cn-sw-determinism-boundary`.  
- Host agents/ as default runtime surface → no; only justify a verifier **role**.  
- Business PR multi-axis review → link `cn-ai-dev-code-review` when out of band.  
- Stage ordering → `cn-sw-orchestration` (consumes verified bit).

## Clarify first

- **What needs judgment after checker green?**  
- **Producing role == grading role?** Usually forbidden for high cost.  
- **Isolation need?** Process boundary vs prompt contract enough?  
- **Human gates?** Irreversible / legal / release.  
- **Fix rounds** before stop/waive?

## The options

| Option | Use when |
|--------|----------|
| **Separate verifier skill/pass** | Same host; different contract; after checker |
| **Subagent verifier** | Strong isolation; host supports; still after checker |
| **Human review gate** | Irreversible / legal / release |
| **Adversarial lenses** | Named critique angles (security, UX, traceability) |
| **Skip independent review** | Low-cost drafts only; document residual risk |

### Binding with orchestration

```text
produce → checker → verifier → (pass → next | fail → fix ≤N | waive logged | stop)
```

Verifier must not re-implement existence checks. Author may fix; author may not sole-approve.

## Required design output

1. No-self-grade invariant (yes/no + exceptions).  
2. Verifier mechanism (skill pass / subagent / human).  
3. Preconditions: checker green.  
4. Fix-round cap + waive logging.  
5. When human is mandatory.  
6. Explicit “agents/ not required” unless isolation+host demand.

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Author rubber-stamps | Separate verifier contract; eval trap |
| Verifier asked to check files exist | Refuse; send to checker |
| Infinite fix loops | Cap N; stop; escalate human |
| Subagent unavailable | Fall back to second skill pass |
| Waive everything | Log + block ship/irreversible still |

## How to apply

1. List judgment claims (quality OK, approved, ready).  
2. Assign verifier mechanism per claim.  
3. Bind orchestration verified bit.  
4. Set fix-round cap.  
5. Decision table + Stress.

## Dos and don'ts

**Do**
- Keep checker and verifier separate.  
- Prefer second skill pass before adding agents/.  
- Log waives.

**Don't**
- Don't let producer self-approve high-cost claims.  
- Don't default-on host agents/ for “professionalism”.  
- Don't confuse design-doc review (`cn-design-doc-review`) with pipeline verifier.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Failure cost | Drives human vs LLM verifier |
| Fix rounds N | Common default 2 |
| Subagent support | Host matrix |
| Waive rate | Process smell |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| No self-grade | Honesty | Latency/cost | Toy-only failure cost |
| Subagent always | Isolation | Ops weight | Host lacks subagents — use skill pass |

## Related building blocks

- `cn-sw-determinism-boundary` · `cn-sw-orchestration` · `cn-sw-verification-stack` · `cn-sw-runtime-surface`

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
