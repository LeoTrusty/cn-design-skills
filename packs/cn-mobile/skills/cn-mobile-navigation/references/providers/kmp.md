# cn-mobile-navigation — provider: kmp

Shared navigation **carefully**. UI back stack is still platform (or Decompose/Voyager).

## Options → APIs

| Generic option | Typical KMP mapping |
|----------------|---------------------|
| Single stack | Platform nav or Decompose stack |
| Tabs + nested stacks | Platform tabs; nested children per tab |
| Graph / typed routes | Shared destination sealed types; platform adapters |
| Path/args identity | Shared id models in args |
| Shareable params | Shared deep-link parser → destination |
| Opaque client state | Platform UI state |
| Modal as destination | Platform modal destinations |
| Local overlay | Platform-only |
| Auth gate | Shared session gate → platform redirect |
| Deferred deep link | Shared intent store; platform entry delivers URI |

## Share boundary

| Prefer shared | Keep platform / careful |
|---------------|-------------------------|
| Destination ids, deep-link parse, auth gate policy | Widget graphs, animations, system back quirks |
| Decompose / Voyager if team commits | Forcing one UI nav API across iOS+Android without force |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | System back + multi-Activity | Platform back; shared destination sealed types |
| iOS | UINavigationController / SwiftUI path | Shared deep-link parse only |
| KMP | Over-sharing UI nav | Share ids/policies; not animations |
| Compose Multiplatform | CMP nav ≠ identical iOS feel | Budget UX deltas; don't force one graph API |
| Hybrid | Host is platform WebView | Shared allowlist policy; platform stack entry |

## Fork reminder

Strip Decompose/Voyager — destination and deep-link rules in `SKILL.md` remain.
