# cn-mobile-hybrid-webview — provider: generic

| Knob | Starter |
|------|---------|
| Host default | Native for core; WebView for content/ops |
| Trust | First-party allowlist only |
| Bridge | Versioned explicit methods; no god-exec |
| Session | Native-owned; short-lived inject |
| Open budget | Measure cold WV; pool only if critical |
| Offline package | Signed + checksum; optional |
| H5 APIs | Same BFF rules as native (`networking`) |
