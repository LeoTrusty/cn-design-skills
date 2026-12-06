# cn-mobile-screen-composition — provider: flutter

Flutter packages / feature folders; shell from `go_router`.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Screen-local | Widget in feature folder |
| Shell + outlet | ShellRoute / nested Navigator chrome |
| Feature module island | Package or folder: UI + repository wiring + errors |
| Slots / children | Builder / child slots |
| Design-system primitive | Shared `ui` package — no domain fetch |
| Headless + skin | Controllers/Notifiers + widgets |
| Lazy-mount heavy | Deferred import / mount when visible |
| i18n-ready | `flutter_localizations` / ARB catalogs |

## Package boundary

| Do | Don't |
|----|-------|
| `features/<x>` owns screens + wiring + errors | Fetch inside DS Button/TextField |
| Promote DS at ≥3 real call sites | Cross-feature circular imports |

## Fork reminder

Strip package/ShellRoute names — composition options in `SKILL.md` still decide.
