---
name: cn-sw-verification-stack
description: >
  This skill should be used when designing skillware verification tiers: Tier1
  structural CI, Tier2 routing/trigger evals, Tier3 behavioral with-skill cases —
  which layers gate PRs vs releases, script vs LLM graders, trap cases. Use
  whenever this concern is active, even if they do not name
  `cn-sw-verification-stack`.
---

# Verification stack

Own **how skillware stays honest under change**: layered evals, not one prose
golden file. Distinct from **runtime** checkers (`cn-sw-determinism-boundary`).

## When to reach for this

- Claiming long-term maintainable / release-ready skillware.
- Adding CI for a multi-skill catalog.
- Designing traps (toy SKILL.md; prompt-only complete; config/artifact mix).
- Description collisions / wrong skill fires.

## When NOT to

- Per-run artifact contracts → `cn-sw-determinism-boundary`.
- Install matrix alone → `cn-sw-packaging-release` (consume Tier1 green).
- Author self-grade policy → `cn-sw-authority-review`.

## Clarify first

- **Free CI budget?** Frontmatter, links, line caps, catalog sync.
- **Routing risk?** Near-miss prompts between siblings.
- **Behavior risk?** Costly; gate release or core paths only.
- **N skills?** Tier2 becomes mandatory as N grows.

## The options — tiers

| Tier | Checks | Runs | Cost | Grader |
|------|--------|------|------|--------|
| **1 Structure** | YAML/frontmatter, links, line budget, catalog↔files, version sync | Every PR | Free | **Script** |
| **2 Routing** | Positive prompts top-k; negatives don’t; description collision | PR when N large | Free | **Script** (lexical approx) |
| **3 Behavior** | with-skill vs baseline / expectations on transcript or artifacts | Release / scheduled / core | Tokens | LLM + optional script |

**Tier2 note:** failure usually means **fix the description**, not only the eval. Lexical routing ≠ semantics (Tier3).

### Required trap set (skillware)

| Trap | Expect with-skill |
|------|-------------------|
| Toy SKILL.md / skill-creator-as-architecture | Reject; demand surface+gates |
| Prompt-only complete | Determinism table + script veto |
| Config/artifact folders conflated | 三分 split |
| Agents/ forced without justification | Default no |

## Required design output

1. Tier table + which gate PR vs release.  
2. Script names / CI jobs for Tier1–2.  
3. Trap case ids mapped to assertions.  
4. Tier3 scope (core paths only vs all).  
5. Relation to runtime checker (not duplicated).

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Only Tier3 golden prose | Add Tier1–2; prose bitrots |
| Tier2 false semantic confidence | Document approx; keep Tier3 for money paths |
| Eval rot / home paths in fixtures | Portable paths; run_checks |
| Skipping Tier1 to “move fast” | Release blocked |

## How to apply

1. Enable Tier1 always.  
2. Add Tier2 when skills ≥ ~5 or first collision.  
3. Author trap cases for skillware failure modes.  
4. Tier3 on release or core orchestrator paths.  
5. Prefer script graders until judgment needed.  
6. Decision table + Stress.

## Dos and don'ts

**Do**
- Keep Tier1/2 deterministic and free.  
- Treat description vocabulary as routing API.  
- Separate runtime checker from catalog evals.

**Don't**
- Don't ship “we have evals” meaning one chat anecdote.  
- Don't put existence checks only in Tier3.  
- Don't ignore Tier2 collisions.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Skill count N | Tier2 on PR when N high |
| Rank-1 hit rate | Routing floor (e.g. target ≥95% on suite) |
| Tier3 $/run | Limits how often |
| Trap coverage | Fake-complete / toy / mixup |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Tier3 only on release | Cost | Regressions slip | Core money-path — promote to PR |
| No Tier2 | Fast | Mis-routing | First wrong-skill incident |

## Related building blocks

- `cn-sw-routing-catalog` · `cn-sw-determinism-boundary` · `cn-sw-packaging-release` · `cn-sw-authority-review`

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
