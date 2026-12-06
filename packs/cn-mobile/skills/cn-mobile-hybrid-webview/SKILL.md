---
name: cn-mobile-hybrid-webview
description: >
  This skill should be used when the user asks about mobile WebView, hybrid H5
  containers, JSBridge, offline web packages, WKWebView, Android WebView hosting
  business pages, or when a feature should be native vs WebView. Design WebView as
  a first-class business host with trust, perf, and nav contracts. Use it whenever
  this concern is active, even if they do not name `cn-mobile-hybrid-webview`.
---

# Hybrid WebView (business host)

Treat WebView as a **first-class destination / island**, not an anonymous
`iframe`. It owns URL allowlists, bridge contracts, cold-open cost, and failure
UX — while navigation, security storage, and HTTP transport stay with their
owners.

## When to reach for this

- Shipping marketing / ops / mid-tier features in H5 inside the app.
- Choosing native screen vs full-page WebView vs embedded hybrid island.
- Designing JSBridge / message handlers, file/camera bridges, cookie/session.
- Offline web package / resource intercept to cut first open.
- White screen, pool/reuse, and hybrid release versioning.

## When NOT to

- Pure native UI composition — `cn-mobile-screen-composition`.
- Stack/tab/deep-link graph without a web host — `cn-mobile-navigation`.
- HTTP retry/BFF for native API clients — `cn-mobile-networking` (compose: H5
  still may call the same BFF).
- Token storage / pinning alone — `cn-mobile-security` (bridge trust composes).

## Clarify first

- **Why WebView?** Change cadence, reuse web team, store bypass for content — or habit?
- **Host shape?** Full destination, sheet, or in-screen island?
- **Trust?** First-party only? Any user-generated URL?
- **Bridge surface?** What can H5 invoke (nav, pay, camera, clipboard)?
- **Session?** Cookie / token injection / header injection — who owns refresh?
- **Perf budget?** First open cold WebView vs pooled; offline package?
- **Version skew?** App binary vs H5 bundle vs bridge API version.

## The options

| Option | Use when |
|--------|----------|
| **Native screen** (default when core journey) | Performance, a11y, offline write, store-critical UX |
| **Full-page WebView destination** | Content/ops pages; web owns UI; native owns chrome/nav |
| **Embedded hybrid island** | Native shell + H5 body (feeds, articles) |
| **System browser / Custom Tabs / SFSafariView** | Untrusted or rare external links |
| **First-party allowlist only** (default) | All in-app WebView loads |
| **Versioned JSBridge** | H5↔native capabilities with explicit API levels |
| **WebView pool / pre-warm** | Cold open on critical hybrid journeys |
| **Offline web package / intercept** | Stable assets; cut radio on repeat open |
| **BFF-shaped H5 APIs** | H5 would waterfall domain calls (same rule as native) |

## Trade-offs

| Option | What it solves | What it worsens | Change it when… |
|--------|----------------|-----------------|-----------------|
| Native | Perf/a11y/offline depth | Ship cadence slower for content | Ops needs daily copy/layout → hybrid |
| Full WebView dest | Fast content ship | Dual runtime; bridge/security tax | Journey is checkout/core → native |
| Embedded island | Mixed UX | Focus/scroll/gesture fights | Island becomes whole screen → destination |
| System browser | Strong isolation | Leave-app friction; no bridge | Need session continuity → first-party WV |
| Allowlist | Shrinks XSS/open-redirect blast | Ops friction for new hosts | Break-glass hosts → explicit review |
| Versioned bridge | Safe evolve | Contract discipline | Ad-hoc `eval` bridges → ban |
| Pool / pre-warm | Faster first open | Memory; lifecycle leaks | Rare pages → on-demand create |
| Offline package | Repeat open fast | Package publish + integrity | Assets change every session → skip |
| BFF for H5 | One RTT; shaped DTO | God-BFF temptation | Single call already → skip |

## Behavior under stress

- **Open redirect / evil URL in WebView:** phishing inside app chrome.
  *Mitigate:* allowlist; never load arbitrary query `url=`; prefer verified App Links out.
- **Bridge as root:** H5 calls pay/file without native re-auth.
  *Mitigate:* sensitive actions re-confirm in native; bridge ≠ authz
  (`cn-mobile-security`).
- **Token in query / localStorage:** leakage via logs, XSS, debug.
  *Mitigate:* inject short-lived session via native; prefer httpOnly where model allows.
- **White screen / slow first open:** cold Chromium/WK init on mid-tier.
  *Mitigate:* pool; pre-warm on idle; offline package; skeleton from native
  (`cn-mobile-runtime-perf`, `cn-mobile-error-ux`).
- **Bridge version skew:** old app + new H5 (or reverse) breaks checkout.
  *Mitigate:* negotiated API level; feature detection; fail closed with native fallback.
- **Cookie / ITP / third-party wipe:** session random logout.
  *Mitigate:* first-party hosts; document cookie policy; native session source of truth.
- **File / camera bridge abuse:** broad `*` permissions to H5.
  *Mitigate:* per-action prompts; least privilege; audit bridge catalog.
- **Offline package integrity miss:** tampered assets.
  *Mitigate:* signed package + checksum; pin update channel.

**Monitor:** hybrid open success, white-screen rate, bridge error rate, package
hit rate, allowlist rejects, p95 time-to-first-content.

## How to apply

1. Decide **native vs hybrid** per journey (Clarify) — default native for money/auth.
2. Pick host shape (destination vs island vs system browser).
3. Write allowlist + bridge catalog + API level; compose security.
4. Set open budget; choose pool / offline package only with numbers.
5. Align H5 data with networking BFF rules; remote-state if native caches bridge results.
6. Platform → `references/providers/<platform>.md`.
7. Decision table.

## Dos and don'ts

**Do**
- Version the bridge; allowlist hosts; native chrome for trust signals.
- Give H5 a clear fail path (native retry / close) — not infinite blank.
- Treat hybrid release as app+H5+bridge triple versioning.

**Don't**
- Don't use WebView for untrusted arbitrary URLs with app session injected.
- Don't expose a god-bridge (`execNative(json)`).
- Don't call disk HTML cache "offline-first" without package integrity + update policy.

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| Cold WebView open p95 | Pool / pre-warm / offline package |
| Bridge call rate on critical path | Thin bridge; move work native/BFF |
| Package size / update cadence | Offline package viability |
| Allowlist reject rate | Misconfig vs attack signal |
| Hybrid vs native share of sessions | Invest in pool vs migrate to native |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`
(Android WebView vs WKWebView differ sharply).

## Related building blocks

- `cn-mobile-navigation` — *registers* WebView destinations / return stacks
- `cn-mobile-screen-composition` — *places* hybrid islands vs native islands
- `cn-mobile-security` — *owns* trust boundary; bridge is a capability surface
- `cn-mobile-networking` — *BFF*/HTTP for H5 and native; not the bridge ACL
- `cn-mobile-runtime-perf` — *budgets* open cost, memory of pools
- `cn-mobile-error-ux` — *white screen* / load fail / bridge fail UX
- `cn-mobile-offline-sync` — only if hybrid writes durable native intents
- `cn-mobile-requirements-scoping` — *matrix* native vs hybrid vs CMP

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
