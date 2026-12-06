# cn-mobile-security — provider: kmp

Shared policy; secrets via expect Keychain/Keystore or encrypted settings.

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Server-enforced authz | Shared API clients still hit server checks |
| Platform secure storage | expect Keychain/Keystore; or encrypted `multiplatform-settings` |
| Short-lived access tokens | Shared token store interface |
| Certificate pinning | Platform engine config — careful rotation |
| Public config only | commonMain public constants |
| Verified links | Platform association files; shared deep-link allowlist |
| Root/jailbreak signals | Platform soft signals |

## Boundary

| Share | Platform |
|-------|----------|
| Authz assumptions, token TTL policy, link allowlist | Keychain/Keystore expectants |
| Public config constants | Pinning engine wiring + rotation |

Never put private keys in commonMain. Token interfaces hide platform storage.

## Fork reminder

Strip expect/Keystore names — authz and storage classes in `SKILL.md` decide.
