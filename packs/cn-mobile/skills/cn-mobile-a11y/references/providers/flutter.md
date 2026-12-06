# cn-mobile-a11y — provider: flutter

Flutter `Semantics` / Merge / Exclude mapping.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Platform controls first | Material/Cupertino controls with built-in semantics |
| Semantic traversal order | Widget order; `Semantics` sort keys when needed |
| Managed focus | `FocusNode` / `FocusScope`; restore on sheet dismiss |
| Names + hints | `Semantics(label:, hint:, button: …)` |
| Live announcements | `SemanticsService.announce` |
| Dynamic Type | `MediaQuery.textScaler`; flexible layouts |
| Reduced motion | `MediaQuery.disableAnimations` / respect OS |

## Composition

| Concern | Prefer |
|---------|--------|
| Group control+label | `MergeSemantics` |
| Decorative | `ExcludeSemantics` |
| Custom painted | Explicit `Semantics` — do not spam static text |

## Fork reminder

Strip Semantics/MergeSemantics — journey and focus rules in `SKILL.md` still decide.
