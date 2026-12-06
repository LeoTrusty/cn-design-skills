# cn-mobile-security — provider: flutter

`flutter_secure_storage` + careful TLS overrides.

## Options → APIs

| Generic option | Typical Flutter mapping |
|----------------|------------------------|
| Server-enforced authz | Backend entitlement — always |
| Platform secure storage | `flutter_secure_storage` (Keychain/Keystore) |
| Short-lived access tokens | In-memory access; refresh in secure storage |
| Certificate pinning | HttpClient/IO overrides or dio adapter — dual pins + rollout |
| Public config only | Dart define / asset config — no secrets |
| Verified links | App Links / Universal Links |
| Root/jailbreak signals | Soft risk only |

## Pinning caution

Bad rotation → mass outage. Prefer backup pins, staged enable, monitor TLS
failure rate. Prefer not pinning unless threat model requires it.

| Don't | Do |
|-------|-----|
| Tokens in `shared_preferences` plaintext | `flutter_secure_storage` |
| Custom scheme-only auth return | App / Universal Links + state |
| Private keys in assets | Server-only secrets |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Keystore + App Links assetlinks | Verified links; rotate pins carefully |
| iOS | Keychain + ATS + Universal Links | Match accessibility; no scheme-only auth |
| Hybrid / JavascriptChannel | Broad channel = capability leak | Explicit channels; native re-confirm sensitive |
| Pinning | Mass outage on bad rotate | Dual pins + staged enable |

## Fork reminder

Strip flutter_secure_storage names — options in `SKILL.md` remain.
