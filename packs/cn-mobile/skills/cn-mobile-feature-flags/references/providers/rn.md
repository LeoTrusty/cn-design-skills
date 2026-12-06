# cn-mobile-feature-flags — provider: rn

RN evaluation + store staged rollout. Flags are **not** authz.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Release / experiment / kill | Remote SDK (LaunchDarkly, Firebase Remote Config, etc.) |
| Server bootstrap + cache | Bootstrap endpoint → memory/disk; sticky per install |
| Bundled default + remote refresh | Ship default JSON in binary; refresh after start |
| Store staged rollout | App Store / Play staged release — complements flags |
| OpenFeature | Use where team standardizes evaluation API |
| Removal workflow | Delete branches after 100%; track min app version |

## Timing

| Concern | Prefer |
|---------|--------|
| Above-fold layout | Resolve before first interactive or accept default |
| Offline | Bundled safe default; money paths fail closed |
| Provider down | Per-flag fail open/closed — never “all on” |

## Fork reminder

Strip SDK names — flag classes and fail defaults in `SKILL.md` still decide.
