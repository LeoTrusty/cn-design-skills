# Documentation · 文档

给人看的介绍文档放在 **`docs/intro/{locale}/`**（不是 claim 归属真源；真源在 `meta/`、代码与各 pack）。

| Language | Index |
|----------|--------|
| **中文** | [docs/intro/zh/](./intro/zh/README.md) |
| **English** | [docs/intro/en/](./intro/en/README.md) |

根目录快速入口：

- [README.md](../README.md)（中文）
- [README.en.md](../README.en.md)（English）

## Layout · 布局

| 路径 | 是什么 | 不是 |
|------|--------|------|
| `docs/intro/{zh,en}/` | 仓级介绍 / 组合 / 旅程（双语） | pack 对外调用面；Agent 协议面 |
| `docs/protocol/` | 仓级受管协议（升格后） | 空目录 ≠ 已升格 |
| `docs/review/` · `docs/design/` · `docs/generated/` | review / 定稿产物 / 生成物根 | 默认介绍读集 |
| `docs/design/cn-docs-protocol-dev-flow-doc-types.md` | docs-protocol 阶段评估（开发流程×类型；artifact） | standing / protocol；默认 R0 |
| `packs/*/docs/` | **可安装模块自己的**公开面（GUIDE / scenarios …） | 仓级 `intro` 复述百科 |
| `stewards/*/docs/` | steward 场景与 distill | 用户介绍（人读介绍在 `docs/intro/*/modules/{tool-framing,docs-protocol}/`） |

## Bilingual convention · 双语约定

| Rule | 说明 |
|------|------|
| 路径 | 仓级介绍：`docs/intro/zh/*` 与 `docs/intro/en/*` **成对**；文件名相同 |
| 根 README | 中文主入口 `README.md` + 英文镜像 `README.en.md` |
| Pack 对外文档 | 以各 pack `docs/` 为单一归属；仓级 `intro` **只链**，不复制长文 |
| 契约/meta | `meta/*.md` 保持**单一权威语言（中文）**；英文看 `docs/intro/en/concepts.md` |
| 改介绍时 | 改 zh 必改 en（或开 issue 标 `docs-i18n`） |
| 加语言 | 新建 `docs/intro/<locale>/`，在本页加一行索引；**不要**再把 locale 抬到 `docs/` 顶层 |

## Map · 目录

| Topic | 中文 | English |
|-------|------|---------|
| Getting started | [zh/getting-started.md](./intro/zh/getting-started.md) | [en/getting-started.md](./intro/en/getting-started.md) |
| Concepts（含名词扫读） | [zh/concepts.md](./intro/zh/concepts.md) | [en/concepts.md](./intro/en/concepts.md) |
| 规范术语（定义真源） | [protocol/glossary.md](./protocol/glossary.md) | 同上（中文 SoT） |
| **Composition** | [zh/composition.md](./intro/zh/composition.md) | [en/composition.md](./intro/en/composition.md) |
| **Senior path** | [zh/senior-path.md](./intro/zh/senior-path.md) | [en/senior-path.md](./intro/en/senior-path.md) |
| Packs index | [zh/packs.md](./intro/zh/packs.md) | [en/packs.md](./intro/en/packs.md) |
| **Modules** | [zh/modules/](./intro/zh/modules/README.md) | [en/modules/](./intro/en/modules/README.md) |
| **Stewards** | [zh/stewards.md](./intro/zh/stewards.md) | [en/stewards.md](./intro/en/stewards.md) |
| Journey: 鲜到家 | [zh/journeys/xiandaojia.md](./intro/zh/journeys/xiandaojia.md) | [en/journeys/xiandaojia.md](./intro/en/journeys/xiandaojia.md) |
| Journey: Skillware | [zh/journeys/ashare-skillware.md](./intro/zh/journeys/ashare-skillware.md) | [en/journeys/ashare-skillware.md](./intro/en/journeys/ashare-skillware.md) |
| Maintainers | [zh/maintainers.md](./intro/zh/maintainers.md) | [en/maintainers.md](./intro/en/maintainers.md) |

`cn-ai-dev` 不设 modules 专页；见 packs 一览。旧路径 `docs/intro/zh` · `docs/intro/en` 已迁到 `docs/intro/{zh,en}`。

**对外模块示例：** `cn-skillware` 以 [packs/cn-skillware/docs/GUIDE.md](../packs/cn-skillware/docs/GUIDE.md) 为唯一入口；仓级 modules 仅链接桩。
