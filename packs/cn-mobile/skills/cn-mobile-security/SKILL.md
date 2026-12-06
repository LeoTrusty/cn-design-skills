---
name: cn-mobile-security
description: >
  This skill should be used when the user asks about mobile app security, secure
  storage, Keychain/Keystore, certificate pinning, jailbreak/root detection,
  secrets in the binary, deep-link trust, or client trust boundaries. Design
  mobile trust boundaries and mitigations. Use it whenever this concern is
  active, even if they do not name `cn-mobile-security`.
---

# Mobile security (client trust boundary)

Assume anything shipped in the binary is **readable by a determined user**.
Design trust boundaries: what the client may decide, what must be enforced on
the server, and which platform APIs reduce credential / data leakage.

Pairs with `cn-fe-web-security` for trust-boundary *thinking*; mobile owns
storage, pinning, binary secrets, and deep-link trust.

## When to reach for this

- Secure storage for tokens / secrets (Keychain, Keystore, EncryptedSharedPrefs).
- TLS / certificate pinning decisions.
- "Is this string a secret?" in the app binary or config.
- Deep link / App Link / Universal Link trust and open-redirect style abuse.
- Root/jailbreak posture for high-risk apps.

## When NOT to

- Pure UX deny screens — `cn-mobile-error-ux`.
- Feature flags as permissions — `cn-mobile-feature-flags` (still enforce server-side).
- Backend auth protocol design alone without client sinks (still note token storage).

## Clarify first

- **Trust boundary** — what can a rooted / instrumented device forge?
- **Secrets** — anything in binary/assets that must stay server-only?
- **Token storage** — memory vs secure enclave / keystore class?
- **Authn vs authz** — presence of token ≠ permission.
- **Deep links** — which hosts/paths are trusted? signed verification?
- **Threat model** — consumer app vs finance/health (higher bar)?

## The options

| Option | Use when |
|--------|----------|
| **Server-enforced authz** (default) | Any privileged read/write |
| **Platform secure storage** | Refresh tokens / keys at rest |
| **Short-lived access tokens** | Limit blast radius of theft |
| **Certificate pinning (selective)** | High-value APIs; pinned SPKI/set |
| **Public config only in client** | Origins, feature defaults — never private keys |
| **Verified App / Universal Links** | Trusted deep entry; avoid raw custom schemes for auth |
| **Root/jailbreak soft signals** | Risk scoring — not sole authz |

## Trade-offs

| Option | What it solves | What it worsens | Change it when |
|--------|----------------|-----------------|----------------|
| Server authz | Real security | Must duplicate checks at API | N/A — do not remove for "app only" |
| Secure storage | At-rest theft harder | Migration / backup quirks | Accessibility needs → tune accessibility flags carefully |
| Short-lived tokens | Stolen token window ↓ | Refresh complexity / offline | Pair with `cn-mobile-offline-sync` |
| Pinning | MITM harder | Broken when cert rotates badly | Prefer backup pins + controlled rollout |
| Public config only | No secret leakage | Forces server for privileged ops | Tempted to embed API keys → stop |
| Verified links | Spoofed deep links ↓ | Setup/hosting cost | Auth callbacks need verified hosts |
| Root detection | Extra risk signal | False positives; bypassable | Never sole gate for money moves |

## Behavior under stress

- **Secrets in binary / plist / gradle:** extractable.
  *Mitigate:* only public values; private keys stay server.
- **Tokens in plaintext prefs / logs:** trivial theft.
  *Mitigate:* secure storage; redact logs (`cn-mobile-observability`).
- **Pinning without rotation plan:** mass outage on cert change.
  *Mitigate:* dual pins; remote kill / staged pin update; monitor TLS fail rate.
- **Custom URL scheme for auth:** hijackable.
  *Mitigate:* App Links / Universal Links + state/nonce.
- **Client-only "security" UI:** hide button; API still allows.
  *Mitigate:* server entitlement checks.

**Monitor:** auth failure spikes, TLS/pinning failure rate, secure-storage error rate, deep-link reject rate, secret-scan CI.

## How to apply

1. List privileged operations → server authz required.
2. Inventory secrets, token storage, deep-link entry points.
3. Choose storage class + token lifetime; pinning only if threat model needs it.
4. Verify link hosting / association files.
5. Decision table; weakest point = bypass path.

## Dos and don'ts

**Do:** Enforce authz on server; treat client checks as UX; keep secrets off the binary.  
**Don't:** Rely on obfuscation, hiding UI, or feature flags for authorization; don't pin without a rotation drill.

## Numbers that matter

| Quantity | Why |
|----------|-----|
| Access-token TTL | Theft window |
| Pinning failure rate | Outage vs MITM posture |
| Deep-link reject / mismatch | Spoof pressure |
| Secrets found in CI scan | Binary hygiene |

## Choosing a provider

Default generic. Named platform → `references/providers/<platform>.md`.

## Related building blocks

- `cn-mobile-navigation` — *deep links* / return paths
- `cn-mobile-hybrid-webview` — *allowlist* / bridge ACL surface (compose trust)
- `cn-mobile-networking` — *TLS* / pinning / BFF edge placement
- `cn-mobile-feature-flags` — *not* entitlement
- `cn-mobile-observability` — *security-relevant* telemetry hygiene
- `cn-mobile-offline-sync` — *local data* at-rest sensitivity

## References

- `references/providers/generic.md`
- `references/providers/rn.md`
- `references/providers/flutter.md`
- `references/providers/kmp.md`
- `references/deep-dive.md`
- OWASP MASVS / Mobile Top 10 (threat framing)
