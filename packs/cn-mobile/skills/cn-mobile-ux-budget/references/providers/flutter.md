# cn-mobile-ux-budget — provider: flutter

DevTools + package boundaries for Flutter budgets.

## Measure

| Budget | Typical Flutter tooling |
|--------|------------------------|
| Cold → interactive | DevTools Timeline; custom frame callbacks |
| Frame / scroll | Performance overlay / DevTools; mid-tier device lab |
| Binary / download | `flutter build` size analysis; deferred components if used |
| Memory / OOM | DevTools memory; image `cacheWidth`/`cacheHeight` |

## Forced moves (Flutter-flavored)

| Miss | Prefer |
|------|--------|
| Cold start | Defer plugin init; post-frame work |
| List jank | `ListView.builder`; simplify cells; Isolates for parse |
| Fat binary | Tree-shake; asset audit; split packages |
| Memory | Decode budget; dispose controllers |

Align feature packages so lazy-mount and deferred imports are possible.

## Fork reminder

Strip DevTools names — budget table in `SKILL.md` still owns gates.
