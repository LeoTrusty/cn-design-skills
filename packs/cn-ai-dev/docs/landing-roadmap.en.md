# cn-ai-dev landing roadmap: packs as blocks, expand the periphery, ship in real repos

> **What we will build:** not more encyclopedias. Use existing `packs/cn-*` blocks as the base, keep **cn-ai-dev as the kernel**, expand an outer **periphery** that installs into real repos and runs sparse-human coding changes, then prove it on real projects.  
> Chinese SoT: [landing-roadmap.md](./landing-roadmap.md) · Philosophy → [philosophy.md](./philosophy.md) · Recipes → [scenarios.md](./scenarios.md) · Composition → [docs/intro/en/composition.md](../../../docs/intro/en/composition.md).

---

## 1. One-liner

**Kernel:** `cn-ai-dev-*` (route → autonomy → impl loop → evidence → ready-for-PR)  
**Periphery:** install, hosts, lean repo shell, link-outs to product/FE/BE/delivery/skillware, runnable samples  
**Landing:** full loops in real business repos; measure human-gate count and rework — not another prose design.

---

## 2. Three layers (no ownership theft)

```text
┌─────────────────────────────────────────────────────────────┐
│ Periphery (to expand)                                       │
│  · Lean repo shell (AGENTS / CONSTRAINTS / Map / Status)    │
│  · Host entry (Cursor / Claude commands & agents)           │
│  · Optional Skillware shell (installable, script gates)     │
│  · simples / pilot repos                                    │
│  · Thin handoff to delivery (local green → PR → ship gates) │
└───────────────────────────▲─────────────────────────────────┘
                            │ consume / link (bare skill names)
┌───────────────────────────┴─────────────────────────────────┐
│ Kernel (exists; avoid encyclopedia bloat)                   │
│  cn-ai-dev-design + router / context / autonomy /           │
│  impl-spec · slice · loop · verification · review · …       │
└───────────────────────────▲─────────────────────────────────┘
                            │ short-link on hotspot; never copy
┌───────────────────────────┴─────────────────────────────────┐
│ Sibling packs (block source)                                │
│  product · frontend · mobile · backend · agent ·            │
│  delivery · skillware                                       │
└─────────────────────────────────────────────────────────────┘
```

| Layer | Does | Does not |
|-------|------|----------|
| **Kernel** | Change contract + execution loop | JTBD, FE/BE encyclopedias, CI topology |
| **Periphery** | Make the kernel installable, stable, linkable | Copy product/FE/BE skill bodies into ai-dev |
| **Sibling packs** | Scope / architecture / ship / skill-product deep-write | Replace the impl loop |

Ownership stays in `meta/OWNERSHIP.pack.md`.

---

## 3. What “expand the periphery” means

### P0 — Repo landing shell (every pilot)

| Piece | Role | Relies on |
|-------|------|-----------|
| Lean constitution / constraints / Map / Status | Less wandering; read/write points have a home | `project-context` · `bootstrap` |
| Opening prompt templates | Intent + autonomy tier + no auto-ship | [scenarios](./scenarios.md) |
| Single contract SoT | OpenAPI/proto; impl-spec binds `flow-id` | `impl-spec` + FE/BE link-out |

### P1 — Executable link-outs to sibling packs

| Real-dev blocker | Periphery | Link |
|------------------|-----------|------|
| No MVP / refusals | Stop; product session or consume handoff | `cn-product-design` |
| API / consistency / QPS fuzzy | Short design; do not invent in impl-loop | `cn-backend-design` etc. |
| FE budget / state ownership fuzzy | Same | `cn-frontend-design` |
| Ship after merge | After ready-for-PR | `cn-delivery-design` |

### P2 — Optional product shell (skillware-shaped)

When the team needs installable + configurable + script veto for fake-complete, wrap with skillware blocks; kernel remains ai-dev. See [cn-skillware philosophy](../../cn-skillware/docs/philosophy.md). **Do P0/P1 pilots before P2.**

### P3 — Samples and measurement

Pilot iterate / research→promote / hotfix; count gates, `UNVERIFIABLE`, scope drift; keep `meta/evals` plus field notes.

---

## 4. Recommended landing sequence

```text
1. Pick a brownfield pilot (code + tests)
2. Install cn-ai-dev (+ product / FE / BE as needed)
3. bootstrap or brownfield-align → lean shell in-repo
4. Autonomy tier: ready-for-PR; no auto-ship
5. One iterate: router → context → autonomy → spec → slice → loop → verify → review
6. Fuzzy scope/architecture → switch pack entry; write back handoff / anchors
7. Human accepts the PR; delivery only if shipping
8. Retro: gates only at open / ambiguous AC / irreversible / accept?
9. (Optional) skillware-package verify scripts + install shell
```

Success: continuous impl loop; command/artifact evidence for “built”; missing domains solved by **link-out**; at least one intent → ready-for-PR path retellable.

---

## 5. Related

| Doc | Role |
|-----|------|
| [landing-roadmap.md](./landing-roadmap.md) | Chinese SoT |
| [philosophy.md](./philosophy.md) | Why sparse humans |
| [scenarios.md](./scenarios.md) | Eight recipes |
| [composition](../../../docs/intro/en/composition.md) | Family big picture |
