---
name: cn-sw-packaging-release
description: >
  This skill should be used when designing skillware packaging and release: npm
  products, marketplace plugins, skills-cli git trees, VERSION/MANIFEST, multi-host
  install matrices, setup-after-update for install-state migration. Use whenever
  this concern is active, even if they do not name `cn-sw-packaging-release`.
---

# Packaging and release

Own **how the product is versioned, installed, updated, and verified across hosts**
— including what setup may rewrite in config **layer 1** and migrate **layer 2**.

## When to reach for this

- Choosing npm vs marketplace vs `npx skills add`.
- Multi-host ship matrix + smoke.
- Release provenance (VERSION, MANIFEST.sha256, scanner TOML).
- Defining “after update, run setup”.

## When NOT to

- Overlay survival semantics / merge order → `cn-sw-config-overlay`.
- Per-host path quirks only → `cn-sw-host-adapter`.
- Tier definitions → `cn-sw-verification-stack` (release **requires** Tier1 green).

## Clarify first

- **Distribution channel(s)?**
- **Hosts in v1 matrix?**
- **Version SoT?** package.json / VERSION / bmod.toml — one authority.
- **Update story?** Who runs setup after `skills update`?
- **Supply chain?** SHA manifest, provenance, plugin scanner.

## The options

| Option | Pattern | Use when |
|--------|---------|----------|
| **skills-cli git path** | modules via `skills add` | Portable content modules |
| **Marketplace / plugin.json** | Claude/Cursor plugin UX | Discoverability |
| **npm product + install scripts** | bins/hooks/matrices | Full harness CLI |
| **Hybrid** | skills for content + npm for bin/hooks | Need both |

### Update contract (required)

1. Content update (`skills update` / npm bump).  
2. **Setup** rewrites rebuildable install-state (layer 1).  
3. Setup **migrates** overlays on rename; never deletes artifacts (layer 3).  
4. Tier1 structure green before tagging release.

## Required design output

1. Channel + version SoT.  
2. Host matrix: install command + smoke.  
3. Setup responsibilities (layer 1 write / layer 2 migrate).  
4. Release checklist: Tier1 (+ Tier2 if required) green.  
5. Provenance artifacts if shipping broadly (MANIFEST optional).

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Update without setup | Docs + status skill warns drift |
| Setup wipes custom | custom outside skill tree; migrate map |
| Setup wipes output | Forbidden; artifact-truth policy |
| Version drift across manifests | Single SoT + sync check in Tier1 |
| Host install works, hooks missing | Host matrix gap column |

## How to apply

1. Pick channel for v1 (avoid three channels day one).  
2. Declare version SoT + sync check.  
3. Write setup duties with config-overlay.  
4. Fill host install/smoke matrix with host-adapter.  
5. Gate release on verification Tier1.  
6. Decision table + Stress.

## Dos and don'ts

**Do**
- Run setup after every content update path.  
- Keep one version authority.  
- Smoke-install at least one clean project per host in matrix.

**Don't**
- Don't treat `skills update` alone as full upgrade.  
- Don't ship without Tier1.  
- Don't put user overlays inside paths overwritten by update.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Hosts in matrix | Adapter generation threshold |
| Modules/packages | Monolith vs multi-add |
| Update frequency | Setup UX cost |
| External installs | Provenance / SHA need |

## Trade-offs

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| skills-cli only | Simple | Weak bin/hooks story | Need Stop hooks product-wide |
| npm + skills hybrid | Full surface | Two release trains | Solo author / one host |

## Choosing a provider

`references/providers/generic.md` + `skills-cli` / host files.

## Related building blocks

- `cn-sw-config-overlay` · `cn-sw-host-adapter` · `cn-sw-verification-stack` · `cn-sw-runtime-surface`

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
- `references/providers/skills-cli.md`
- `references/providers/claude-code.md`
- `references/providers/cursor.md`
