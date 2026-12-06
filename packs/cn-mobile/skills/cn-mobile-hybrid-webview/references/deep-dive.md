# cn-mobile-hybrid-webview — deep dive

Prefer SKILL.md tables. Interview / ops notes below.

## Decision ladder (per journey)

1. **Must it be native?** Money, strong a11y, heavy offline write, store-critical.
2. Else **first-party WebView destination** with allowlist + versioned bridge.
3. Else **embedded island** if native chrome must wrap H5 body.
4. **System browser** for untrusted / rare external.

## Bridge contract sketch

| Field | Rule |
|-------|------|
| API level | Integer; H5 feature-detects |
| Methods | Explicit catalog; no stringly `eval` |
| Authz | Native re-check for pay/PII; flag≠authz |
| Errors | Typed codes → native error UX |
| Logging | Never log tokens / PII payloads |

## Offline package vs remote-state

| Concern | Owner |
|---------|-------|
| Signed H5 asset bundle / intercept | **this skill** (+ runtime-perf) |
| API entity freshness after H5 actions | `cn-mobile-remote-state` if native caches |
| Durable native write from H5 intent | `cn-mobile-offline-sync` |

## Distill REJECT

- Encyclopedia of `NSURLProtocol` vs `WKURLSchemeHandler` without allowlist/integrity decision.
- "Hybrid = faster delivery" without bridge version + trust model.
