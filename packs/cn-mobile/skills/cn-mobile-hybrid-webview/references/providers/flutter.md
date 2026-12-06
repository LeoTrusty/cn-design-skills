# cn-mobile-hybrid-webview — provider: flutter

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Full-page destination | Route with `webview_flutter` (or platform view) |
| Embedded island | `WebViewWidget` inside feature widget |
| System browser | `url_launcher` external / in-app browser modes |
| Bridge | `JavascriptChannel` / `runJavaScript` — explicit channels |
| Allowlist | Guard `NavigationDelegate` / navigation requests |
| Session inject | Cookie managers / headers on first load |
| Pool | Reuse controllers carefully across routes |

## Flutter-specific notes

- Platform views have gesture/scroll competition with Flutter scrollables.
- Hybrid composition mode / performance differs Android vs iOS — measure both.
- Prefer feature detection over assuming channel exists after hot restart only.

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Platform-view hybrid composition cost | Prefer full-page dest if island janks |
| iOS | WKWebView + gesture arena | Native chrome; careful nested scroll |
| Channels | God `JavascriptChannel` | Explicit named channels + API level |
| Offline package | Asset intercept integrity | Signed package; checksum before load |

## Fork reminder

Strip plugin names — host shape and trust rules stay in `SKILL.md`.
