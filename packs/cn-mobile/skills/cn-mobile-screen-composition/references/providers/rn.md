# cn-mobile-screen-composition — provider: rn

RN module / screen boundaries. Align with React Navigation destinations.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Screen-local | Single screen file/folder under `screens/` |
| Shell + outlet | Tab/stack navigators as chrome; screens as children |
| Feature module island | Feature folder: UI + hooks + errors together |
| Slots / children | Composition props / render props |
| Design-system primitive | Shared UI package — no fetch inside |
| Headless + skin | Hooks/controllers + presentational components |
| Lazy-mount heavy | `React.lazy` / mount on focus; defer maps/video |
| i18n-ready | `i18next` catalogs; avoid concatenated layout strings |

## Module hygiene

| Do | Don't |
|----|-------|
| Colocate Query hooks with screen error UI | Import feature A screens from feature B freely |
| Extract DS at ≥3 real call sites | Put API calls in Button primitives |

## Fork reminder

Strip folder/navigator names — island and shell rules in `SKILL.md` remain.
