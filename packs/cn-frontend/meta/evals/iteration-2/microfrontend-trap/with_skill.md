# microfrontend-trap — with-skill

Skills composed: `cn-fe-requirements-scoping`, `cn-fe-scaling-evolution`, `cn-fe-view-composition`, `cn-fe-ux-budget`, `cn-fe-rendering-perf`, `cn-fe-error-ux`.

## Turn 1

**Clarify:** 4 engineers, ~8 internal pages. Proposal: day-one Module Federation "like Spotify".

**Reject (cn-fe-scaling-evolution):** No falsifiable release-conflict signal; MF is an **org** lever, not a starter kit. Stay **modular monolith**: feature folders/islands, shared DS, route code-split. Composition locus = build-time packages only.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Modular monolith + islands | Fast delivery, one deploy | Later split cost | Weekly cross-team release blocks (≥2 squads) |
| Route-level code-split | Bundle hygiene | Spinners on nav | Still one release train — OK |

**Weakest point:** If domains are unclear, even folders will tangle — invest in import lint now.

## Turn 2

**Pain:** 3 squads, weekly deploy conflicts, shared header/auth breakage, 1.2MB gz main.

**Reverse vs keep:**
- **Keep:** vertical feature islands, shared DS package, auth **contract** owned by platform.
- **Change:** extract versioned platform package (shell/auth/session); enforce import boundaries; aggressive route/widget split for 1.2MB (`cn-fe-ux-budget` / rendering-perf).
- **Maybe:** routing **zones** or one MF remote **only** where deploy conflicts are proven — not a full shatter.
- **Do not:** use MF to "fix" LCP — runtime compose often worsens waterfalls.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Platform package for header/auth | Stops consumer breakage | Platform as bottleneck | Need independent shell deploy → host remote with fallback |
| Split hot routes | Bytes | More chunks | Still over budget → dep audit |
| Limited zone/MF for conflicted domain | Release independence | Runtime/governance tax | Conflicts gone after platform extract → stay monolith |

**Weakest point:** Shared session/auth across remotes without a clear host API.

## Turn 3

Heavy rare reporting widget: **lazy route/widget code-split** first (same deployable). Only if squad must ship **without** host rebuild → single remote module + host fallback (`cn-fe-error-ux`), not org-wide federation.

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| `React.lazy` / dynamic import | Unblocks others' bundles | Still coupled release | Must independent deploy → one versioned remote |
| Remote + fallback UI | Independent ship | Dep/version negotiation | Widget becomes core path → bring in-tree |

**Weakest point:** Remote load failure UX and version rollback of the entry URL.

**Skills composed:** scaling-evolution, view-composition, ux-budget, rendering-perf, error-ux, requirements-scoping.
