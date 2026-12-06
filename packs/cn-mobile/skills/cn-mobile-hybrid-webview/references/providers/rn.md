# cn-mobile-hybrid-webview — provider: rn

React Native often embeds a WebView module (`react-native-webview` or OEM fork).

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Full-page destination | Screen with `WebView` + native header |
| Embedded island | Inline `WebView` in feature component |
| System browser | `Linking` / Custom Tabs / SFSafari via libs |
| Bridge | `onMessage` / `injectedJavaScript` — prefer explicit message protocol |
| Allowlist | Validate URL before `source.uri`; block redirects off-list |
| Session inject | Native headers / cookie managers — avoid tokens in query |
| Pool / pre-warm | Keep mounted offscreen carefully; watch memory |

## RN-specific notes

- Bridge traffic crosses JS thread — don't chatty-poll native from H5 on scroll.
- New Arch / Fabric timing can affect mount; measure cold open on mid-tier.
- Deep links into hybrid screens still go through React Navigation (`navigation`).

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Chromium WebView version skew; file access | Allowlist; disable broad file; measure OEM WV |
| iOS | WKWebView process / ITP cookies | Native session SoT; ATS; script handlers only |
| JS bridge | Bridge on JS thread + H5 | Versioned messages; thin catalog |
| Memory | Pooled WV + RN screens | Bound pool size; tear down on low memory |

## Fork reminder

Strip module names — allowlist, bridge versioning, and native-vs-hybrid ladder remain.
