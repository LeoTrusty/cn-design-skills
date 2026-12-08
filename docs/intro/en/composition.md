# Cross-pack composition

[中文](../zh/composition.md) · [EN index](./README.md)

Each pack is **installable alone**; senior usage **chains packs** via handoff and ownership.

## Big picture (start here)

Eight entry points are `cn-*-design` orchestrators. Each only invokes building blocks **inside its pack**. Across packs: **handoff / bare skill names only** — no relative paths into another pack.

**Two easy mistakes:**

1. **`packs/cn-ai-dev/skills` has no product skills.** JTBD / MVP / refusals / Gherkin / handoff live only under `cn-product-*`. ai-dev **consumes** handoff (binds `flow-id`); if scope is fuzzy, **link out** — never rewrite a PRD here.
2. **`cn-ai-dev-research` is engineering recon, and it runs early.** Tech/article feasibility *before* iterate — default stop; **not** product problem framing. It does **not** wait for FE/BE design packs to finish. Brownfield/hotfix can enter `cn-ai-dev-design` directly; architecture packs are **short-linked on hotspots**, not a hard gate in front of every change.

```text
  [product scope]         [system shape]              [how to change code]     [ship]
  cn-product-design       cn-frontend|mobile|…        cn-ai-dev-design         cn-delivery-design
  (only product deep-write) cn-agent|skillware        (no product skills)
       │ handoff ─────────► domain designs ──hotspot──►│
       │                                               │
       │  or skip full architecture: brownfield /      │
       │  hotfix / engineering research ───────────────►│
       │                                               │
       │         early in-pack: research → (promote) → iterate
       │         → verification → code-review → ready-for-PR
       └──── fuzzy scope: return to product ───────────┘
                                                         │
                                                         ▼ prod
                                                 cn-delivery-design
```

| Stage | Entry | vs ai-dev |
|-------|-------|-----------|
| What / MVP | `cn-product-design` | **only** product deep-write; none inside ai-dev |
| System shape | `cn-*-design` (FE/mobile/BE/agent/skillware) | link on hotspot; **not** always a prerequisite |
| Change code | `cn-ai-dev-design` | `research` **early**; iterate/… after |
| Ship | `cn-delivery-design` | **after** ready-for-PR |

One session, **one primary orchestrator**; switch entry skills explicitly when another domain lights up.

## Two layers

```text
① Inside a pack: cn-*-design invokes building blocks (Skills composed)
② Across packs: product handoff → domain designs → (optional) ai-dev → delivery
```

Cross-pack references use **bare skill names only** (see `meta/NAMING.md`).

## cn-ai-dev: full skill chain (inside the pack)

Entry: `cn-ai-dev-design` (`/design-ai-dev`). Recipes → [scenarios.md](../../../packs/cn-ai-dev/docs/scenarios.md).

```text
cn-ai-dev-design
    ├─1─ change-router → type + recipe + human-gate density
    ├─2─ project-context → R0 lean Constitution / Map / Status
    ├─3─ autonomy-contract → continue/stop · write-points A/B/C
    ├─early─ research | brownfield-align | docs-adr | bootstrap
    │         (research defaults to stop; promote → iterate)
    ├─code─  iterate/hotfix: impl-spec → task-slice → impl-loop
    │        refactor / dep-bump → …
    ├─*─ verification → code-review → ready-for-PR
    ├─?─ decision-docs · flow-diagram
    └─no product skills here — link out─
         cn-product-* | cn-frontend|mobile|backend|agent|skillware-design | cn-delivery-*
```

| Skill | Role |
|-------|------|
| `cn-ai-dev-design` | Orchestrator |
| `cn-ai-dev-change-router` | Change type → recipe |
| `cn-ai-dev-project-context` | Lean AGENTS / Map / Status |
| `cn-ai-dev-autonomy-contract` | How far AI may run |
| `cn-ai-dev-research` | **Early** eng recon (not product JTBD) |
| `cn-ai-dev-brownfield-align` | **Early** docs ↔ code drift |
| `cn-ai-dev-bootstrap` | Greenfield lean skeleton |
| `cn-ai-dev-impl-spec` | Implementation AC (consumes handoff) |
| `cn-ai-dev-task-slice` | Atomic slices |
| `cn-ai-dev-impl-loop` | Isolate → TDD → commit |
| `cn-ai-dev-verification` | Evidence / DoD |
| `cn-ai-dev-code-review` | Review → ready-for-PR |
| `cn-ai-dev-refactor-wave` | Behavior-locked refactor |
| `cn-ai-dev-decision-docs` | ADR / decision ladder |
| `cn-ai-dev-flow-diagram` | Change-map render |

This pack **stops at ready-for-PR**; CI/canary/IaC → `cn-delivery-*`.

## Other orchestrators (one line each)

| Orchestrator | Typical early blocks (abbrev.) |
|--------------|--------------------------------|
| `cn-product-design` | framing → mvp-cut → journey → handoff |
| `cn-frontend-design` | scoping → routing / server-state / composition … |
| `cn-mobile-design` | scoping → navigation / offline / lifecycle … |
| `cn-backend-design` | scoping → api / storage / consistency / messaging … |
| `cn-agent-design` | scoping → tools / memory / sandbox / cost … |
| `cn-skillware-design` | scoping → surface / orchestration / verify / package … |
| `cn-delivery-design` | scoping → ci-gates / release / progressive / rollback … |
| `cn-ai-dev-design` | see full chain above |

## Typical chains

**Product (XianDaoJia):** `cn-product` → `cn-frontend` + `cn-backend` (+ mobile) → `cn-ai-dev` → optional `cn-delivery` — [journey](./journeys/xiandaojia.md)

**Agent product:** thin `cn-product` → `cn-agent` → optional `cn-ai-dev` / `cn-delivery`; UI shells use FE/Mobile.

**Skillware:** `cn-skillware-design` → link `cn-agent-*` / `cn-ai-dev-*` when needed — [journey](./journeys/ashare-skillware.md)

**Code-only (brownfield):** existing handoff or explicit assumptions → `cn-ai-dev-design` → short-link domain design on hotspots → `cn-delivery` to ship.

Recipes → [cn-ai-dev scenarios](../../../packs/cn-ai-dev/docs/scenarios.md); autonomy philosophy → [philosophy](../../../packs/cn-ai-dev/docs/philosophy.md); periphery landing → [landing-roadmap.en.md](../../../packs/cn-ai-dev/docs/landing-roadmap.en.md).

## Minimal handoff fields

Problem + metrics · named refusals / MVP(2–4) · journeys empty/error/deny · flow-id · **target pack**. Architecture packs must not invent product scope silently. `cn-ai-dev` binds impl-spec to flow-id; if product is fuzzy, stop and return to product.

Ownership one-liners and install tips: mirror of [zh/composition.md](../zh/composition.md); source of truth `meta/OWNERSHIP.md`.
