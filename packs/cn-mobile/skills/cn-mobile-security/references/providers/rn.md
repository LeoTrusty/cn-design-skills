# cn-mobile-security — provider: rn

RN secure storage + linking. Server authz remains mandatory.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Server-enforced authz | API checks — app UI never sole gate |
| Platform secure storage | `react-native-keychain` (Keychain/Keystore) |
| Short-lived access tokens | Memory + refresh from secure storage |
| Certificate pinning | Pinning libs / native modules — **rotation plan required** |
| Public config only | Env/`react-native-config` public values only |
| Verified App / Universal Links | Android App Links / iOS Universal Links for auth return |
| Root/jailbreak signals | Risk SDK — soft signal only |

## Don'ts

- Tokens in `AsyncStorage` plaintext or logs.
- Custom URL schemes as sole auth callback.
- Embed private API keys in the binary.

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Keystore / biometric gated secrets; App Links verify | Prefer verified links; short-lived tokens |
| iOS | Keychain accessibility; ATS; Universal Links | Match accessibility to logout story |
| Hybrid bridge | H5 as capability surface | Allowlist + re-auth for pay/file; no god-bridge |
| Pinning | Breakage on rotate | Backup pins + staged rollout |

## Fork reminder

Strip Keychain module names — storage/authz options in `SKILL.md` still hold.
