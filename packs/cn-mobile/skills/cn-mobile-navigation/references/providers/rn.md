# cn-mobile-navigation — provider: rn

React Navigation mapping (stacks/tabs + linking). Generic IA still owns decisions.

## Options → APIs

| Generic option | Typical RN mapping |
|----------------|-------------------|
| Single stack | `@react-navigation/native-stack` |
| Tabs + nested stacks | Bottom tabs; each tab owns a stack |
| Graph / typed routes | Typed param lists; codegen optional |
| Path/args identity | `route.params` entity ids |
| Shareable params | Params / linking path+query for filters |
| Opaque client state | Screen-local / store — not params |
| Modal as destination | Stack `presentation: 'modal'` / sheet screens |
| Local overlay | Absolute View / portal — not in linking |
| Auth gate | Nested navigators / conditional screens after hydrate |
| Deferred deep link | Linking config + persist intent until session ready |

## Linking

| Concern | Prefer |
|---------|--------|
| Config | `linking` prefixes + screen path map |
| Cold start | Wait for auth/bootstrap before `navigate` to target |
| Custom schemes | Prefer verified App/Universal Links for auth returns |

## 平台特有压力

| Surface | Pressure | Design lever |
|---------|----------|--------------|
| Android | Back / task affinity; App Links verify | Nested stacks per tab; verified hosts |
| iOS | Universal Links + scene restore | Deferred deep link until session ready |
| Hybrid dest | WV screen in stack vs external browser | Register hybrid routes; return stack owned native |
| State restore | Process death loses memory selection | Put entity ids in route params |

## Fork reminder

Strip React Navigation names — tabs vs stack and deep-link rules in `SKILL.md` remain.
