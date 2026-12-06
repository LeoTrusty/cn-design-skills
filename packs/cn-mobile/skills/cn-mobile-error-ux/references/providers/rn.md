# cn-mobile-error-ux — provider: rn

RN presentation mapping. Expected async failures are data states, not throws.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Inline status | Field/`Text` error under control |
| Section skeleton | Placeholder Views matching layout |
| Screen-level empty/error | Screen component + retry CTA |
| Error boundary | React `ErrorBoundary` around islands |
| Global banner | NetInfo offline banner / session banner |
| Degraded partial UI | Per-section Query `isError` |
| Blocking deny | Full-screen deny + support CTA |
| Permission rationale | OS dialogs + Settings deep link |
| Pending / sync status | Outbox pending chip (`cn-mobile-offline-sync`) |
| Stale-with-warning | Cached data + subtle refresh-failed hint |

## Boundaries vs Query errors

| Kind | Handle as |
|------|-----------|
| Render/lifecycle throw | `ErrorBoundary` |
| Network / 4xx/5xx | Query/SWR error → inline/section UI |
| Offline | NetInfo banner; keep stale if safe |

`Alert.alert` for rare blocking confirms — not field validation spam.

## Fork reminder

Strip ErrorBoundary/NetInfo — presentation options in `SKILL.md` still hold.
