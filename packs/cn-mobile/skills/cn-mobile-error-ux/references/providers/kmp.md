# cn-mobile-error-ux — provider: kmp

Shared error **models**; UI presentation stays per platform.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Inline / section / screen | Shared sealed `UiError` → platform widgets |
| Error boundary | Platform isolation (Compose error; SwiftUI) |
| Global banner | Platform banner driven by shared connectivity/session state |
| Degraded partial | Shared Result per section; platform composes |
| Blocking deny | Shared authz failure code → platform full screen |
| Permission path | Platform permission UX; shared feature flags for soft degrade |
| Pending / stale | Shared outbox/cache age → platform chips |

## Share boundary

| Share | Platform |
|-------|----------|
| Error taxonomy, retry policy, copy keys | Snackbar/banner/Alert visuals |
| Connectivity / session signals | Exact OS permission sheets |

## Fork reminder

Strip sealed-class names — inline vs screen vs degrade in `SKILL.md` still decide.
