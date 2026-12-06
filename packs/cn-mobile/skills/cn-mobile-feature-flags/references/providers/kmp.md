# cn-mobile-feature-flags — provider: kmp

Shared evaluation core; remote fetch + UI gates per platform.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Release / experiment / kill | Shared evaluator over bundled + remote snapshot |
| Server bootstrap + cache | Shared repository; disk via settings/SQLDelight |
| Bundled default + remote | Shared default map in commonMain |
| Store staged rollout | Platform store consoles — complement only |
| OpenFeature | Shared evaluation interface if adopted |
| Removal workflow | Shared flag inventory; delete in common + apps |

## Boundary

| Share | Platform |
|-------|----------|
| Flag keys, defaults, fail policy, sticky id | SDK wrappers, store rollout UI |
| Evaluation API (OpenFeature-shaped optional) | Binary version stamp into context |

Never treat flags as server authz (`cn-mobile-security`). Old binaries retain
flag code for months — removal needs min-version tracking.

## Fork reminder

Strip OpenFeature/KMP module names — flag taxonomy in `SKILL.md` still holds.
