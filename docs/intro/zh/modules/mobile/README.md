# cn-mobile — 介绍

[English](../../../en/modules/mobile/README.md) · [模块索引](../README.md) · [高级](./advanced.md) · [架构](./architecture.md)

App 端设计 pack。公共力在 SKILL + `generic.md`；栈映射：`rn` / `flutter` / `kmp`。

## 何时用

- 原生 / 跨端 App、冷启、包体积、弱网  
- **离线同步 / 进程死亡 / Hybrid WebView**（本包深写，非 FE 贴皮）  

尽早写清交付形态：**纯原生 / Hybrid / RN·Flutter / KMP domain / CMP UI**。

## 入口

| 类型 | 名 |
|------|----|
| Skill | `cn-mobile-design` |
| Command | `/design-mobile` |

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-mobile
```

Pack README：[cn-mobile](../../../../../packs/cn-mobile/README.md) · [GUIDE](../../../../../packs/cn-mobile/docs/GUIDE.md)

## 定稿案例

| 材料 | 路径 |
|------|------|
| 消费者 Feed smoke | [smoke-consumer-feed.md](../../../../../packs/cn-mobile/docs/design/smoke-consumer-feed.md) |
| 离线笔记 smoke | [smoke-offline-notes.md](../../../../../packs/cn-mobile/docs/design/smoke-offline-notes.md) |
| 设计目录 | [docs/design/](../../../../../packs/cn-mobile/docs/design/) |
