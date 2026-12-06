# cn-mobile-runtime-perf — provider: rn

React Native. Generic TTID/TTFD still apply, but RN adds **JS bundle phases**
that native-only designs do not have.

## Cold-start map（RN-specific）

| Phase | Meaning | Typical killers |
|-------|---------|-----------------|
| Native launch | Process + RN host Activity/AppDelegate | Native SDK / provider tax (see `android.md` / `ios.md`) |
| **Bundle load / eval** | Map Hermes bytecode (or load bundle) + top-level JS | Fat bundle; heavy module top-level side effects |
| **TTR** (time to render) | First React tree paints | Huge root tree; sync work in first render |
| **TTI** (time to interactive) | Critical screen usable | Blocking data; deferred work still on critical path |

Expo vocabulary: Launch → Bundle load → TTR → TTI.  
Rough map: **TTR ~ first RN frame (TTID-ish)**; **TTI ~ TTFD**. Android `TotalTime`
from `am start -W` often stops at first frame — **not** TTI.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Colocate state | Push `useState` down; avoid high-churn Context at root |
| Stage TTID / native | Thin native Application; App Startup on Android host |
| Cut JS cold path | **Hermes** (default since RN 0.70+); confirm bytecode in **release** |
| Defer module eval | `inlineRequires`; `React.lazy` / deferred screens — defers **eval**, not download |
| Defer non-critical init | After TTR: `requestIdleCallback` / post-render effects (**not** deprecated `InteractionManager` as strategy) |
| Shell-first | Native splash → cached shell → hydrate; don't block TTR on feed network |
| Shrink binary/assets | Hermes size win; strip locales; audit native SDKs |
| Virtualize lists | `FlatList` / FlashList; stable `keyExtractor` |
| Off UI / JS thread | Move CPU off JS where possible; avoid bridge in scroll |
| Cut bridge chatter | Batch native calls; New Arch still punish per-frame chatter |
| Image decode budget | Resize; avoid full-res decode for thumbs |

## Measure

| Do | Don't |
|----|-------|
| Release + Hermes on mid-tier device | Judge cold start on Metro/debug (no AOT bytecode path) |
| Track TTR **and** TTI separately | Celebrate Android TotalTime alone |
| Confirm Hermes actually enabled in binary | Assume default without checking |

## Hot-path notes

| Concern | Prefer |
|---------|--------|
| Scroll jank | FlashList/FlatList windowing; stable row identities |
| JS thread stalls | Profile; cut top-level imports; Hermes |
| Re-renders | Selectors; `React.memo` on expensive rows only after proof |
| Crash visibility | **Do not defer** crash SDK until after TTI |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android host | Provider tax + slower cold than iOS often | App Startup; Baseline Profile on host; mid-tier lab |
| iOS host | Prewarming skews “cold”; dyld frameworks | Label prewarm; thin AppDelegate |
| Bridge / New Arch | Per-frame native chatter | Batch; keep scroll path JS-only where possible |
| Hybrid WebView | Cold WV + RN mount | Pool/pre-warm (`hybrid-webview`) |

## Fork reminder

Strip Hermes/TTR/TTI/FlatList — budgets and stage/defer levers in `SKILL.md` still decide.
Host-native work → also open `android.md` / `ios.md`.
