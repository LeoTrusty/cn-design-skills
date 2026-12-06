# cn-mobile-skills

App 端设计 pack。公共力在 SKILL + `generic.md`；栈映射：`rn` / `flutter` / `kmp`。

与 frontend 重叠的原则：**镜像**对应 `cn-fe-*`（client/remote 状态、屏幕组合、性能、预算、网络/BFF、可观测、安全、a11y、flags），本包只写端侧差异。离线同步 / 生命周期 / **Hybrid WebView** 为本包深写。

## 本包深写（非 FE 1:1）

| Concern | Owner |
|---------|-------|
| Offline / conflict / outbox | `cn-mobile-offline-sync` |
| Process death / resume | `cn-mobile-app-lifecycle` |
| WebView / JSBridge / offline package | `cn-mobile-hybrid-webview` |

## 交付形态（scoping 矩阵）

`cn-mobile-requirements-scoping` 要求尽早写清：**纯原生 / Hybrid WebView / RN·Flutter / KMP domain / CMP UI**，避免把 CMP 当成「三端差异消失」。
