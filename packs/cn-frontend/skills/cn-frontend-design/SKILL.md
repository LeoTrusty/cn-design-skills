---
name: cn-frontend-design
description: >
  This skill should be used when the user asks about "design the frontend", "React app architecture", "UI architecture", high-level frontend design. Drive open-ended web frontend design by reasoning and composing cn-fe-* blocks. Use it whenever this concern is active, even if they do not name `cn-frontend-design`.
---

# Frontend design (orchestrator)

Drive open-ended web frontend design by reasoning and composing cn-fe-* blocks.

## First action

Load this skill fully, then drive the family reasoning loop in `../../../../meta/REASONING-LOOP.md` (clarify → quantify → compose → trade-offs → stress → pivot). Invoke building-block skills by name via the Skill tool; do not paraphrase their recipes from memory.

## Routing

When a concern becomes active, invoke the owning `cn-*` skill (table below). Typical early sequence:

1. `cn-fe-requirements-scoping`
2. `cn-fe-ux-budget`
3. `cn-fe-routing` + `cn-fe-view-composition`
4. `cn-fe-client-state` ↔ `cn-fe-server-state` + `cn-fe-data-fetching`（接口交互层 / BFF）
5. `cn-fe-error-ux` / `cn-fe-rendering-perf` / `cn-fe-a11y` as budgets demand
6. `cn-fe-web-security` when trust boundaries / XSS / secrets appear
7. `cn-fe-observability` + `cn-fe-feature-flags` when shipping / rollout is in scope
8. `cn-fe-scaling-evolution` when 10× is in scope
9. `cn-fe-architecture-diagram` when the design settles

## Guardrails

- Clarify before designing; quantify before choosing.
- Every major choice: solves / worsens / when-to-change (`meta/TRADEOFF-FRAMEWORK.md`).
- Prefer the cheapest design that meets constraints.
- Keep remote authority out of client stores (ownership boundary).
- Never copy server-cache snapshots into a client store "for global access" — store **ids**, read entities from server state.
- Any remote IO design **must** include `cn-fe-data-fetching` **Required design output**: (A) **Edge API catalog**（path/kind/wire）+ (B) **Interaction map**（类 TanStack：key / query·mutation / enabled / stale·refetch / invalidate·set / UI SoT）. 「BFF=skip / RSC 拼一下」仍要列出 ops；散文「用 Query」不算。Views must not own HTTP.
- Flags are not authorization; edge checks are not data authz.
- Score weakest dimension before wrap-up; never claim perfection.

## Answer contract (every design reply)

Before closing a turn, the answer **must** include:

1. A `Decision | Solves | Worsens | Change it when…` table (≥1 row per major pick).
2. **Weakest point** — one sentence naming what fails first under stress or 10× (honest, not marketing).
3. **Skills composed** — list the `cn-fe-*` blocks actually invoked (not paraphrased from memory).
4. **Skill-tagged headings** — every major / subsection title that a building-block produced must name that skill inline (see below). Untagged loop steps are a contract miss.

Missing the table is a failed trade-off discipline — fix before diagram polish.

### Heading provenance (required)

Readers must see **which skill wrote which section** without scrolling to the footer list.

- Format: `{loop step / topic} · \`cn-fe-…\`` (multiple owners: `+`-join).
- Tag the **owning** skill(s) from the routing table / index — not a paraphrase, not the orchestrator alone unless it truly owns that slice (e.g. trade-off table, skills-composed footer).
- Apply to chat replies **and** persisted `docs/design/` docs.

Examples:

| Heading | Tag |
|---------|-----|
| Clarify — 范围与假设 | `cn-fe-requirements-scoping` |
| Quantify — UX 预算 | `cn-fe-ux-budget` |
| 路由与布局 | `cn-fe-routing` (+ `cn-fe-architecture-diagram` if diagram lives here) |
| 视图组合 / feature islands | `cn-fe-view-composition` |
| 状态归属 | `cn-fe-client-state` + `cn-fe-server-state` |
| 接口交互层 / 数据获取 / BFF | `cn-fe-data-fetching`（+ `cn-fe-server-state` 缓存形 / key） |
| 渲染 / 错误 / a11y / 安全 | respective `cn-fe-rendering-perf` / `error-ux` / `a11y` / `web-security` |
| 可观测 / Flags | `cn-fe-observability` / `cn-fe-feature-flags` |
| 缓存边界 / 10× 演进 | `cn-fe-scaling-evolution` |
| Trade-offs / Skills composed | `cn-frontend-design` (answer contract) |

Bad: `## 2. Quantify — UX 预算` with no skill.  
Good: `## 2. Quantify — UX 预算 · \`cn-fe-ux-budget\``.

## Output

Maintain a running design doc; persist under `docs/design/` when settled; render with the pack diagram skill when stable. Design-doc section titles **must** follow Heading provenance above.

## Related

- `cn-fe-requirements-scoping`
- `cn-fe-ux-budget`
- `cn-fe-routing`
- `cn-fe-client-state`
- `cn-fe-server-state`
- `cn-fe-data-fetching`
- `cn-fe-rendering-perf`
- `cn-fe-error-ux`
- `cn-fe-a11y`
- `cn-fe-web-security`
- `cn-fe-observability`
- `cn-fe-feature-flags`
- `cn-fe-scaling-evolution`
- `cn-fe-architecture-diagram`

## Building-blocks index

| When the problem turns to… | Use skill |
|---|---|
| Scope / MVP screens | `cn-fe-requirements-scoping` |
| Budgets (TTI, interaction) | `cn-fe-ux-budget` |
| URLs / navigation IA | `cn-fe-routing` |
| Layout vs features | `cn-fe-view-composition` |
| Local UI state | `cn-fe-client-state` |
| Remote/cache state | `cn-fe-server-state` |
| API facade / fetch / invalidate / BFF | `cn-fe-data-fetching` |
| Render / bundle / visibility perf | `cn-fe-rendering-perf` |
| Error / empty / deny / offline scope | `cn-fe-error-ux` |
| Accessibility | `cn-fe-a11y` |
| XSS / CSP / secrets / trust | `cn-fe-web-security` |
| RUM / errors / release evidence | `cn-fe-observability` |
| Flags / rollout / kill switch | `cn-fe-feature-flags` |
| 10× evolution / cache layers | `cn-fe-scaling-evolution` |
| Diagram | `cn-fe-architecture-diagram` |
