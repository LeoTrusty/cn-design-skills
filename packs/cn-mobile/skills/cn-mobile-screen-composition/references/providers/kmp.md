# cn-mobile-screen-composition — provider: kmp

Shared **modules** for domain; UI composition usually per platform.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Screen-local | Platform screens |
| Shell + outlet | Platform nav shells |
| Feature module island | Shared domain module + platform UI adapters |
| Slots / children | Platform composition |
| Design-system primitive | Rare shared UI; prefer platform DS |
| Headless + skin | Shared use-cases/ViewModels + platform skins |
| Lazy-mount heavy | Platform lazy; shared flags for defer policy |
| i18n-ready | Shared string keys / moko-resources or platform catalogs |

## Share boundary

| Prefer shared | Prefer platform |
|---------------|-----------------|
| Domain, repository, error models | Widgets, navigation hosts, DS visuals |
| Feature API surfaces | Pixel layout |

Avoid "one Compose UI for iOS+Android" unless product forces it.

## Fork reminder

Strip module names — island vs shell decisions in `SKILL.md` remain.
