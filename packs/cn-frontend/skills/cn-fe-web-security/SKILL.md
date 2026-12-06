---
name: cn-fe-web-security
description: >
  This skill should be used when the user asks about frontend web security, XSS,
  CSP, Trusted Types, dangerous HTML sinks, secrets in the bundle, cookies/CSRF,
  CORS vs authorization, or browser trust boundaries. Design client trust
  boundaries and mitigations. Use it whenever this concern is active, even if
  they do not name `cn-fe-web-security`.
---

# Web security (browser trust boundary)

Assume anything shipped to the browser is **readable by the user**. Design
trust boundaries: what the client may decide, what must be enforced on the
server, and which browser policies reduce XSS/isolation bugs.

Authz at data layer still pairs with `cn-fe-routing` edge optimism.

## When to reach for this

- CSP / Trusted Types / XSS sink review.
- "Is this env var a secret?" in frontend builds.
- Cookie, CSRF, CORS, framing/isolation headers.
- Sanitizing user HTML / markdown.

## When NOT to

- Pure UX deny screens — `cn-fe-error-ux`.
- Feature flags as permissions — `cn-fe-feature-flags` (and still enforce server-side).
- Network TLS/CDN setup alone without app sinks (still note headers).

## Clarify first

- **Trust boundary** — what can a malicious browser user forge?
- **Sinks** — any `innerHTML`, `eval`, `javascript:` URLs, user HTML?
- **Secrets** — anything in bundle/HTML that must stay server-only?
- **Authn vs authz** — cookie presence ≠ permission.
- **Third-party scripts** — who owns them? (`cn-fe-ux-budget` facades)

## The options

| Option | Use when |
|--------|----------|
| **Server-enforced authz** (default) | Any privileged read/write |
| **Strict CSP** | Mitigate XSS; prefer nonce (SSR) or hash (static) |
| **Trusted Types** | Lock dangerous DOM sinks to typed values |
| **Safe rendering** | Prefer text/framework escaping; sanitize if HTML required |
| **Cookie hygiene** | Session cookies: `Secure` `HttpOnly` `SameSite` as appropriate |
| **Isolation headers** | Framing/XSSIish risks: frame denial, CORP/COOP as needed |
| **Public config only in client** | Origins, feature defaults — never private keys |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Server authz | Real security | Must duplicate checks at API | N/A — do not remove for "SPA only" |
| Strict CSP | XSS blast radius ↓ | Breaks inline/third-party until fixed | Start Report-Only → enforce |
| Trusted Types | DOM XSS sinks fail closed | Migration cost | High sink usage → prioritize |
| Sanitize HTML | Rich content | Bypass risk if weak sanitizer | Prefer structured content over HTML |
| Cookie flags | CSRF/theft reduction | Legacy clients | Cross-site embeds need careful SameSite |
| Isolation headers | Clickjack / cross-origin leaks | Embed partners may break | Explicit embed product → tune |
| Public config only | No secret leakage | Forces server for privileged ops | Tempted to embed API keys → stop |

## Behavior under stress

- **CORS as authz:** "browser blocked it" ≠ "API is safe".
  *Mitigate:* authenticate/authorize every request server-side.
- **Secrets in `NEXT_PUBLIC_*` / Vite `VITE_*`:** extractable.
  *Mitigate:* only public values; private keys stay server/BFF.
- **Markdown → HTML XSS:** stored XSS via profile/bio.
  *Mitigate:* sanitizer + CSP; Prefer non-HTML formats.
- **Open redirect:** `?from=` off-site (`cn-fe-routing`).
  *Mitigate:* same-origin allowlist.
- **CSP report noise / broken embeds:** enforce too early.
  *Mitigate:* Report-Only, fix violations, then enforce.

**Monitor:** CSP reports, XSS bug bounty, authz bypass tests, secret-scan CI.

## How to apply

1. List privileged operations → server authz required.
2. Inventory sinks + third-party scripts.
3. Choose CSP mode + Trusted Types plan.
4. Cookie/CSRF story with routing/BFF.
5. Decision table; weakest point = bypass path.

## Dos and don'ts

**Do:** Enforce authz on server; treat client checks as UX; keep secrets off the wire to browsers.  
**Don't:** Rely on CORS, hiding UI, or feature flags for authorization.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| Dangerous sink count | Trusted Types / refactor pressure |
| CSP violation rate | Readiness to enforce |
| Cookie SameSite mode | CSRF posture |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-fe-routing` — *edge gate optimistic*; returnTo allowlist
- `cn-fe-data-fetching` — *BFF* shapes; not domain authz alone
- `cn-fe-feature-flags` — *not* entitlement
- `cn-fe-ux-budget` — *third-party* load policy
- `cn-fe-observability` — *security-relevant* error/telemetry hygiene

## References

- `references/providers/generic.md`
- `references/deep-dive.md`
- [web.dev — Security headers](https://web.dev/articles/security-headers)
- [web.dev — Trusted Types](https://web.dev/articles/trusted-types)
