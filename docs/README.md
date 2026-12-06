# Documentation · 文档

| Language | Index |
|----------|--------|
| **中文** | [docs/zh/](./zh/README.md) |
| **English** | [docs/en/](./en/README.md) |

根目录快速入口：

- [README.md](../README.md)（中文）
- [README.en.md](../README.en.md)（English）

## Bilingual convention · 双语约定

| Rule | 说明 |
|------|------|
| 路径 | 用户文档：`docs/zh/*` 与 `docs/en/*` **成对**；文件名相同 |
| 根 README | 中文主入口 `README.md` + 英文镜像 `README.en.md` |
| Pack 内文档 | `packs/*/docs/` 仍以中文设计定稿为主；对外说明逐步补 `.en.md` 或在 GUIDE 顶部加 EN 摘要 |
| 契约/meta | `meta/*.md` 保持**单一权威语言（中文）**，避免双份合同漂移；英文读者看 `docs/en/concepts.md` 摘要 |
| 改文档时 | 改 zh 必改 en（或开 issue 标 `docs-i18n`）；禁止只更新一侧长期不动 |

## Map · 目录

| Topic | 中文 | English |
|-------|------|---------|
| Getting started | [zh/getting-started.md](./zh/getting-started.md) | [en/getting-started.md](./en/getting-started.md) |
| Concepts | [zh/concepts.md](./zh/concepts.md) | [en/concepts.md](./en/concepts.md) |
| Packs | [zh/packs.md](./zh/packs.md) | [en/packs.md](./en/packs.md) |
| Example: 鲜到家 | [zh/examples/xiandaojia.md](./zh/examples/xiandaojia.md) | [en/examples/xiandaojia.md](./en/examples/xiandaojia.md) |
| Maintainers | [zh/maintainers.md](./zh/maintainers.md) | [en/maintainers.md](./en/maintainers.md) |
