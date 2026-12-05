---
name: cn-agent-requirements-scoping
description: >
  This skill should be used when the user asks how to scope an agent product,
  write agent requirements, choose autonomy level, define success criteria, or
  decide build-vs-buy / agent-vs-workflow. Method for scoping agent systems.
  Use it whenever this concern is active, even if they do not name
  `cn-agent-requirements-scoping`.
---

# Requirements & scoping (Method)

Turn vague "we want an agent" into **jobs, autonomy bounds, success metrics, and
non-goals** so building blocks have something to attach to.

## When to reach for this

- Kickoff / PRD for an agent feature.
- Stakeholders disagree on autonomy vs workflow.
- Need to cut scope before designing tools and loops.

## When NOT to

- Deep tool schema design — hand off to `cn-agent-tool-protocol`.
- Drawing the diagram — `cn-agent-architecture-diagram`.
- Already-scoped incident fix — jump to the owning component.

## Clarify first

- **Prompt vs Workflow vs Agent?** No side effects → prompt; fixed SLA stages →
  workflow; unknown path + tools → agent. Do not agent-ify deterministic jobs.

- **Job-to-be-done?** Trigger, user, desired outcome artifact.
- **Cost of error?** Irreversible? Regulated?
- **Must be agentic?** Or scripted workflow with LLM steps?
- **Time-to-value?** MVP journey #1 only.
- **Constraints?** Data residency, tools available, human staffing for HITL.

## Method steps

1. **List journeys** — top 1–3; pick one MVP.
2. **Define done** — observable artifact / state change (not vibes).
3. **Map actions** — candidate tools; mark side effects.
4. **Set autonomy** — L0 suggest → L1 draft → L2 act with HITL → L3 act in bounds.
5. **Non-goals** — explicitly out of scope for v1.
6. **Metrics** — success rate, $/success, p95, HITL load, escape incidents.
7. **NFR / Runtime Spec** (hosted agents) — availability/RTO-RPO/checkpoint;
   API concurrency vs run concurrency; p95/TTFT/timeouts; retry/idempotency/
   circuit/degrade ladder; traces + quality SLI + kill switch; $/task caps.
   No measurement/acceptance method ⇒ Spec incomplete.
8. **Risks** — injection, data leak, wrong mutation; assign controls.
9. **Handoff** — which Component skills apply next.
   Order: NFR Spec → ADR (queue/checkpoint/obs) → feature Spec → implement.

## Decision cues

**Experience packing:** real guidance is `problem → constraints → decision →
consequences → acceptance` — not noun lists. Interview glossaries are background
only. Cite playbooks **by chapter**, do not paste them into Spec.

| Signal | Prefer |
|--------|--------|
| Interview dumps / glossary-only notes | Background only — rewrite as decision chains |
| Fat playbooks pasted into Spec | Cite by chapter; progressive load |
| Hosted agent Spec missing NFR/Runtime | Fill Runtime Spec before feature details |
| Stable steps, rare exceptions | Deterministic workflow + LLM slots |
| Open-ended research / coding | Agent loop with caps |
| High cost of error | Lower autonomy + HITL |
| No measurable done | Do not build yet — clarify |
| One happy path only | Thin MVP agent, not platform |

## Deliverable shape

- Journey + done predicate
- Autonomy level + HITL points
- Tool shortlist with risk tiers
- Metrics + non-goals
- NFR / Runtime checklist (if hosted)
- Next skills to load

## Related building blocks

- All Component skills for detailed design
- `cn-agent-architecture-diagram` — communicate the shape
- `cn-agent-scaling-evolution` — after MVP exists

## References

- `references/deep-dive.md`
