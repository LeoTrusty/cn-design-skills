# Distill rounds (2026-12) — cn-frontend deepen

Three maintainer rounds after scaffold fill + iteration-1. Sources via
kimi-webbridge + web search (知乎 / 搜狗微信入口 / GitHub / 掘金 / web.dev).
Blogs = raw; decisions validated against ownership + fork test.

## Round 1 — state / orchestrator

| Claim | Landing | Verdict |
|-------|---------|---------|
| Answer must show Decision table + weakest point + skills composed | `cn-frontend-design` | ACCEPT |
| Never sync Query→Zustand; store ids only | client-state + server-state | ACCEPT |
| Context is DI, not a state library | client-state react.md / don'ts | ACCEPT |
| High-freq motion → ref | react.md | ACCEPT |
| Harden eval trap with Query→Zustand temptation | evals.json | ACCEPT |
| Encyclopedia of Redux APIs | — | REJECT |

## Round 2 — perf / budgets / error UX

| Claim | Landing | Verdict |
|-------|---------|---------|
| INP = input + processing + presentation; yield for paint | rendering-perf | ACCEPT |
| Virtualize ≠ fetch less; paginate first | rendering-perf | ACCEPT |
| Field INP before lab; MF is not a perf fix | ux-budget | ACCEPT |
| Skeleton timeboxed to budget; toast ≠ required recovery | error-ux | ACCEPT |
| useMemo on `a+b` | don'ts / trade-offs | ACCEPT (anti) |

## Round 3 — scaling / composition

| Claim | Landing | Verdict |
|-------|---------|---------|
| Composition locus table (build → zones → server → runtime) | scaling-evolution | ACCEPT |
| Falsifiable release-conflict signal before MF | scaling-evolution | ACCEPT |
| NOT for Button reuse / LCP / 1–3 engineers | scaling-evolution | ACCEPT |
| Vertical business slices over horizontal layers | view-composition | ACCEPT |
| GUIDE failure signals 11–13 | docs/GUIDE.md | ACCEPT |

## Completeness note

Pack is **usable for design sessions** (all blocks filled, evals authored,
iteration-1 + run_checks green). Not "finished forever" — deepen under real
project pressure; mobile/agent packs still scaffold.
