# cn-mobile-runtime-perf — provider: rn

React Native mapping. Measure before micro-optimizing; Hermes + lists first.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Colocate state | Push `useState` down; avoid Context/Zustand high-churn |
| Defer non-critical init | Lazy require / post-`InteractionManager.runAfterInteractions` |
| Virtualize lists | `FlatList` / `@shopify/flash-list`; stable `keyExtractor` |
| Simplify cells | Memo row; cut nested Views / heavy shadows |
| Off UI thread | Heavy JS work carefully; native modules for true CPU |
| Cut bridge chatter | Batch native calls; avoid per-frame bridge |
| Shrink binary/assets | Hermes; strip unused locales; audit SDKs |
| Image decode budget | Resize; `resizeMode`; avoid huge decoded bitmaps |
| Prefetch | Intent-based; cancel on leave |

## Hot-path notes

| Concern | Prefer |
|---------|--------|
| Scroll jank | FlashList/FlatList windowing; avoid inline anonymous heavy renders |
| Startup | Defer analytics/AB until after first interactive |
| JS thread stalls | Profile with RN Perf Monitor / Flipper; Hermes bytecode |
| Re-renders | Selectors; `React.memo` on expensive rows only after proof |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Mid-tier GPU / image decode; OEM thermal | Resize decode; simplify cells; measure 40fps floor |
| iOS | Main-thread layout; Instruments time profiler | Cut nested Views; defer non-critical init |
| Bridge / New Arch | Per-frame native chatter | Batch; avoid scroll-path MethodChannel storms |
| Hybrid WebView | Cold Chromium/WK + RN mount | Pool/pre-warm; skeleton from native (`hybrid-webview`) |

## Fork reminder

Strip FlatList/Hermes/bridge — budgets and levers in `SKILL.md` still decide.
