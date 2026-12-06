# cn-mobile-screen-composition — deep dive

Vendor-neutral notes. Prefer SKILL.md tables. Distill (组件化 / 模块化 / feature
module) supplies pressure examples — not library recipes.

## Change-rate sketch — default

Draw screen regions by **who changes them** and **how often**, not by widget
type. Chrome (tabs, nav bars) changes with product IA; feature islands change
with domain rules; primitives change with design system releases.

## Feature island cut — default

Cut at **data + error** boundaries: the island owns its loading/empty/error and
does not leak fetch policy into the shell. Pair with `cn-mobile-error-ux` and
`cn-mobile-remote-state`.

Shell/Tab chrome **must not** own feature business fetches — that is the
interview "god Activity/Fragment" failure mode.

## 组件化 vs 模块化 (decision, not buzzwords)

| Term (CN interview) | Decision meaning here |
|---------------------|------------------------|
| **模块化** | Compile/package boundaries; faster builds; ownership folders |
| **组件化** | Often = modules **plus** standalone run / route injection | 

Climb only with pain: tangled imports → lint boundaries
(`cn-mobile-scaling-evolution` rung 2) → build modules → independent run only if
compile time / team isolation demands it. Splitting at Button/Form granularity
is a **package**, not an island.

## Mobile-specific pressure

- Modal / bottom-sheet stacks often pretend to be "just UI" but own navigation
  and data — treat them as destinations or feature islands, not anonymous overlays
  (`cn-mobile-navigation`).
- Lazy-mount maps/video only when not first-paint critical; reserve layout to
  avoid jump (`cn-mobile-runtime-perf`, `cn-mobile-ux-budget`).
- Cross-feature imports / circular modules → depend inward to primitives; share
  via explicit APIs (same stress row as SKILL).

## Distill REJECT

- "组件化原理" encyclopedia without ownership/change-rate — EVAL-ONLY trivia.
- Copying Android Router essays into generic options — provider/platform only.
