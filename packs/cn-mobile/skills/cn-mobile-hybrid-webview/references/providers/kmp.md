# cn-mobile-hybrid-webview — provider: kmp

WebView hosting is almost always **platform UI**. KMP shares domain/bridge
**contracts**, not a single WebView implementation.

## Options → APIs

| Generic option | Typical mapping |
|----------------|-----------------|
| Shared bridge contract | common API level + method catalog; expect/actual native WV |
| Android host | `WebView` + `WebViewClient` / `WebChromeClient`; care process isolation |
| iOS host | `WKWebView` + script message handlers; ATS |
| Compose Multiplatform | Prefer native/UIKit-Android view interop for WV; don't force CMP WebView |
| Allowlist / session | Shared policy objects; platform enforces |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | WebView process / file URL risks | Allowlist; safe browsing settings |
| iOS | WK process pool / cookie store | Shared session policy; platform cookie API |
| KMP | Temptation to "share WebView" | Share IDL + allowlist only |
| Compose Multiplatform | CMP does not erase WK vs Android WV | Platform expectants; measure open p95 each OS |
| BFF | H5 fan-out under radio | Same aggregation edge as native (`networking`) |

## Fork reminder

Shared contract ≠ shared WebView engine.
