---
name: cn-frontend-design
description: >
  This skill should be used when the user asks about "design the frontend", "React app architecture", "UI architecture", high-level frontend design. Drive open-ended web frontend design by reasoning and composing cn-fe-* blocks. Use it whenever this concern is active, even if they do not name `cn-frontend-design`.
---

# Frontend design (orchestrator)

Drive open-ended web frontend design by reasoning and composing cn-fe-* blocks.

## First action

Load this skill fully, then drive the family reasoning loop in `../../../../meta/REASONING-LOOP.md` (clarify → quantify → compose → trade-offs → stress → pivot) and the Orchestrator 产出合同 in `../../../../meta/DESIGN-CONTRACT.md`. Invoke building-block skills by name via the Skill tool; do not paraphrase their recipes from memory. Prefer **两遍 Compose** (Pass-1 decisions/shell → Pass-2 fill); never silently flip settled decisions.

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
- Prefer the cheapest design that meets constraints — **except** it must not override a settled Decision whose `Change it when…` has not fired (`REASONING-LOOP` Settled 守恒).
- **`status: settled` but body is a stub** (e.g. only Clarify/product shape): do **not** cheapest-fill while claiming settled continuity. Follow `REASONING-LOOP` 残壳闸 — **A** restore prior then patch, or **B** greenfield (`draft`/`supersede`) with honest rebuild. Never invent delta rows 「先前无架构 → add」 under a settled banner.
- Keep remote authority out of client stores (ownership boundary).
- Never copy server-cache snapshots into a client store "for global access" — store **ids**, read entities from server state.
- **Domain status ≠ interaction phase:** server lifecycle fields stay in
  `cn-fe-server-state`; submitting/reconciling/wizard steps in
  `cn-fe-client-state`. Client transition tables improve UX consistency — they
  are **not** domain authz (backend still rejects illegal migrations). Multi-step money paths (checkout/pay) should show an **interaction transition table** including timeout → `reconciling`.
- Any remote IO design **must** include `cn-fe-data-fetching` **Required design output**: (A) **Edge API catalog**（path/kind/wire）+ (B) **Interaction map**（类 TanStack：key / query·mutation / enabled / stale·refetch / invalidate·set / UI SoT）. 「BFF=skip / RSC 拼一下」仍要列出 ops；散文「用 Query」不算。Views must not own HTTP. First-paint multi-resource screens must close the **RTT story** (loader-join and/or screen-shaped aggregate) — BFF=skip is fine **only if** join already meets the quantify budget (see `cn-fe-data-fetching`).
- Quantify: domain default gates OK; **silent tighten/loosen** of KB/ms targets without evidence or 「初值待测」= contract miss (`cn-fe-ux-budget`).
- Flags are not authorization; edge checks are not data authz.
- Score weakest dimension before wrap-up; **Weakest must prefer tensions already stated in Clarify/Quantify** (new hotspots may sit beside, not erase them); never claim perfection.

## Answer contract (every design reply)

Family baseline: `meta/REASONING-LOOP.md` 强制产出章节 + `meta/DESIGN-CONTRACT.md` Orchestrator 产出合同. Before closing a turn, the answer / design doc **must** include:

1. **Clarify block** — assumptions + **named out-of-scope** + MVP (2–4) + screens/journeys with empty/error/deny (or N/A). Prefer a **per-journey table** (empty | error | deny columns), not a happy-path list with a trailing parenthetical.
2. **Quantify block** — UX/budget **numbers table** (units + device/network assumptions). Mark speculative cells **初值待测**; do not silently invent tighter KB/ms than domain defaults without evidence.
3. **Compose blocks** (skill-tagged) — including, when in scope: **state ownership triad** (URL \| client \| server cache) and `cn-fe-data-fetching` **(A) Edge API catalog + (B) Interaction map** (BFF=skip still lists ops). Open-ended designs: **Pass-1 Decision lock** section before Pass-2 fill. Money/multi-step write: **client interaction FSM** table (≠ domain status).
4. A `Decision | Solves | Worsens | Change it when…` table (≥1 row per major pick).
5. **Stress block** — failure × mitigate **table** (≥5 rows or all critical deps). **Own section.** Weakest one-liner must not replace this.
6. **Pivot block** — ≥3 triggers: if signal X → redraw only Y. **Separate from Stress.**
7. **Weakest point** — one sentence naming what fails first; prefer Clarify/Quantify-stated tensions (SEO vs freshness, auth vs guest, etc.).
8. **Skills composed** — list the `cn-fe-*` blocks actually invoked (not paraphrased from memory).
9. **Skill-tagged headings** — every major / subsection title that a building-block produced must name that skill inline (see below). Untagged loop steps are a contract miss.
10. If patching a **`status: settled`** doc: **Decision delta** (prior/new/trigger/keep|change|drop); default patch, no blind full rewrite. If the file is a **settled stub**, choose A restore or B greenfield first (`REASONING-LOOP` 残壳闸).

Missing the Decision table, Stress table, Pivot list, or (when remote IO) catalog+map is a failed contract — fix before diagram polish.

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
| 状态归属 / 交互状态机 vs 域状态 | `cn-fe-client-state` + `cn-fe-server-state` |
| 接口交互层 / 数据获取 / BFF | `cn-fe-data-fetching`（+ `cn-fe-server-state` 缓存形 / key） |
| 渲染 / 错误 / a11y / 安全 | respective `cn-fe-rendering-perf` / `error-ux` / `a11y` / `web-security` |
| 可观测 / Flags | `cn-fe-observability` / `cn-fe-feature-flags` |
| 缓存边界 / 10× 演进 | `cn-fe-scaling-evolution` |
| Pass-1 决策锁 | `cn-frontend-design`（再由各积木在 Pass-2 填充） |
| Stress — 故障与降级 | `cn-frontend-design` (+ owning `cn-fe-error-ux` / security / … rows as needed) |
| Pivot — 触发与重画范围 | `cn-frontend-design`（与 Stress 分节） |
| Trade-offs / Weakest / Skills composed / Decision delta | `cn-frontend-design` (answer contract) |

Bad: `## 2. Quantify — UX 预算` with no skill.  
Good: `## 2. Quantify — UX 预算 · \`cn-fe-ux-budget\``.

## Output

Maintain a running design doc; persist under `docs/design/` when settled; render with the pack diagram skill when stable. Design-doc section titles **must** follow Heading provenance above. Settled docs follow **Settled 守恒** (patch + Decision delta). Use 两遍 Compose on open-ended designs.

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
