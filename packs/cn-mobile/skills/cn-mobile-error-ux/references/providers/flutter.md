# cn-mobile-error-ux — provider: flutter

Flutter presentation mapping. Prefer typed error widgets over silent catches.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Inline status | `InputDecoration.errorText` / helper under field |
| Section skeleton | Shimmer / placeholder matching geometry |
| Screen-level empty/error | Screen body + retry |
| Error boundary | `ErrorWidget.builder` / zone; isolate feature with local handlers |
| Global banner | `MaterialBanner` / `ScaffoldMessenger` |
| Degraded partial UI | Per-section `AsyncValue` error branch |
| Blocking deny | Full-screen deny route |
| Permission rationale | `permission_handler` + open app settings |
| Pending / sync status | Outbox status strip |
| Stale-with-warning | Show cache + banner |

## Framework hooks

| Concern | Prefer |
|---------|--------|
| Framework errors | `FlutterError.onError` + presentation policy |
| Snack vs banner | SnackBar for transient; MaterialBanner for persistent offline/session |
| Expected async | `AsyncValue` / Result — not throw into ErrorWidget |

## Fork reminder

Strip SnackBar/ErrorWidget names — blast-radius options in `SKILL.md` remain.
