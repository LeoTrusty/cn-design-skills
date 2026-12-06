---
name: cn-mobile-design
description: >
  This skill should be used when the user asks about "design a mobile app", React Native / Flutter / KMP architecture, app system design. Drive open-ended mobile app design by composing cn-mobile-* blocks. Use it whenever this concern is active, even if they do not name `cn-mobile-design`.
---

# Mobile design (orchestrator)

Drive open-ended mobile app design by reasoning and composing cn-mobile-* blocks.

## First action

Load this skill fully, then drive the family reasoning loop in `../../../../meta/REASONING-LOOP.md` (clarify → quantify → compose → trade-offs → stress → pivot). Invoke building-block skills by name via the Skill tool; do not paraphrase their recipes from memory.

## Routing

When a concern becomes active, invoke the owning `cn-*` skill (table below). Typical early sequence:

1. `cn-mobile-requirements-scoping` (incl. native / hybrid / CMP matrix)
2. `cn-mobile-ux-budget`
3. `cn-mobile-navigation` + `cn-mobile-screen-composition`
4. `cn-mobile-hybrid-webview` when any journey is H5-hosted or bridge-gated
5. `cn-mobile-client-state` ↔ `cn-mobile-remote-state` + `cn-mobile-networking`（接口交互层 / BFF）
6. `cn-mobile-offline-sync` / `cn-mobile-app-lifecycle` when offline or kill/resume matters
7. `cn-mobile-error-ux` / `cn-mobile-runtime-perf` / `cn-mobile-a11y` as budgets demand
8. `cn-mobile-security` when trust boundaries / secrets / deep-link / bridge trust appear
9. `cn-mobile-observability` + `cn-mobile-feature-flags` when shipping / rollout is in scope
10. `cn-mobile-scaling-evolution` when 10× / KMP·CMP share is in scope
11. `cn-mobile-architecture-diagram` when the design settles

## Guardrails

- Clarify before designing; quantify before choosing.
- Every major choice: solves / worsens / when-to-change (`meta/TRADEOFF-FRAMEWORK.md`).
- Prefer the cheapest design that meets constraints.
- Keep remote authority out of client stores (ownership boundary).
- Never copy remote-cache snapshots into a client store "for global access" — store **ids**, read entities from remote state.
- Any remote IO design **must** include `cn-mobile-networking` **Required design output**: (A) **Edge API catalog**（path/kind/wire）+ (B) **Interaction map**（类 TanStack：key / query·mutation / enabled / stale·refetch / invalidate·merge / UI SoT）. 「BFF=skip」仍要列出 Direct APIs；散文「有个 facade」不算。Screens must not own HTTP.
- Flags are not authorization; client checks are not data authz.
- Score weakest dimension before wrap-up; never claim perfection.

## Answer contract (every design reply)

Before closing a turn, the answer **must** include:

1. A `Decision | Solves | Worsens | Change it when…` table (≥1 row per major pick).
2. **Weakest point** — one sentence naming what fails first under stress or 10× (honest, not marketing).
3. **Skills composed** — list the `cn-mobile-*` blocks actually invoked (not paraphrased from memory).
4. **Skill-tagged headings** — every major / subsection title that a building-block produced must name that skill inline (see below). Untagged loop steps are a contract miss.

Missing the table is a failed trade-off discipline — fix before diagram polish.

Before naming the weakest point, quickly scan (invoke only if in scope): critical-journey SR (`cn-mobile-a11y`)? token/deep-link trust (`cn-mobile-security`)? pending≠confirmed if any outbox (`cn-mobile-error-ux`)?

### Heading provenance (required)

Readers must see **which skill wrote which section** without scrolling to the footer list.

- Format: `{loop step / topic} · \`cn-mobile-…\`` (multiple owners: `+`-join).
- Tag the **owning** skill(s) from the routing table / index — not a paraphrase, not the orchestrator alone unless it truly owns that slice (e.g. trade-off table, skills-composed footer).
- Apply to chat replies **and** persisted `docs/design/` docs.

Examples:

| Heading | Tag |
|---------|-----|
| Clarify — 范围与假设 | `cn-mobile-requirements-scoping` |
| Quantify — UX 预算（含 TTID/TTFD） | `cn-mobile-ux-budget` |
| 导航与 shell | `cn-mobile-navigation` (+ `cn-mobile-screen-composition`) |
| Hybrid / WebView | `cn-mobile-hybrid-webview` |
| 状态归属 / 缓存边界 | `cn-mobile-client-state` + `cn-mobile-remote-state` |
| 接口交互层 / 网络 / BFF | `cn-mobile-networking`（+ `cn-mobile-remote-state` 缓存形） |
| 离线 / outbox | `cn-mobile-offline-sync` |
| 冷启动 / 运行时性能 | `cn-mobile-runtime-perf` (+ lifecycle) |
| 生命周期 / 错误 | respective skills |
| Trade-offs / Skills composed | `cn-mobile-design` (answer contract) |

Bad: `## 2. Quantify — UX 预算` with no skill.  
Good: `## 2. Quantify — UX 预算 · \`cn-mobile-ux-budget\``.

## Output

Maintain a running design doc; persist under `docs/design/` when settled; render with the pack diagram skill when stable. Design-doc section titles **must** follow Heading provenance above.

## Related

- `cn-mobile-requirements-scoping`
- `cn-mobile-ux-budget`
- `cn-mobile-navigation`
- `cn-mobile-screen-composition`
- `cn-mobile-hybrid-webview`
- `cn-mobile-client-state`
- `cn-mobile-remote-state`
- `cn-mobile-networking`
- `cn-mobile-offline-sync`
- `cn-mobile-runtime-perf`
- `cn-mobile-app-lifecycle`
- `cn-mobile-error-ux`
- `cn-mobile-observability`
- `cn-mobile-security`
- `cn-mobile-a11y`
- `cn-mobile-feature-flags`
- `cn-mobile-scaling-evolution`
- `cn-mobile-architecture-diagram`

## Building-blocks index

| When… | Use |
|---|---|
| Scope / platforms | `cn-mobile-requirements-scoping` |
| Budgets / cold start targets | `cn-mobile-ux-budget` |
| Navigation / deep links | `cn-mobile-navigation` |
| Screen / feature composition | `cn-mobile-screen-composition` |
| Hybrid WebView / JSBridge | `cn-mobile-hybrid-webview` |
| Client state | `cn-mobile-client-state` |
| Remote cache / freshness | `cn-mobile-remote-state` |
| API facade / retries / BFF | `cn-mobile-networking` |
| Offline / conflicts | `cn-mobile-offline-sync` |
| Perf / cold start / jank | `cn-mobile-runtime-perf` |
| Lifecycle | `cn-mobile-app-lifecycle` |
| Error / degraded UX | `cn-mobile-error-ux` |
| Crash / ANR / telemetry | `cn-mobile-observability` |
| Trust boundary / secure storage | `cn-mobile-security` |
| Accessibility | `cn-mobile-a11y` |
| Flags / staged rollout | `cn-mobile-feature-flags` |
| 10× evolution | `cn-mobile-scaling-evolution` |
| Diagram | `cn-mobile-architecture-diagram` |
