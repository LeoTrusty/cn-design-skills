# Validate R2 — compound-surfaces

目标：`stewards/cn-tool-framing`  
正文落地：`references/compound-surfaces.md`  
允许新建积木：**no**  
承接 R1 DEFER：**C16**（core + 薄适配器）

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| D1 | 逻辑/校验/规则只在可单测 core；CLI/MCP/App 为薄适配器 | ACCEPT | 默认 | 铁律 One core / Thin adapters |
| D2 | 跨表面同名、限额、默认、错误语义须一致 | ACCEPT | 默认 | 一致契约 |
| D3 | v1 只保证一条到价值路径；第二表面 OOS 或 phase-2 | ACCEPT | 默认 | 一路径 MVP + MVP 切复合 |
| D4 | 业务逻辑在 CLI 与 MCP 双写 = 缺陷 | ACCEPT | 默认 | 双写失败形态 + Don't |
| D5 | CLI→companion skill：先可跑 CLI，skill 教用法不实现逻辑 | ACCEPT | 默认 | 常见复合表 + Companion 分工 |
| D6 | Library-first→thin CLI 为默认可扩展形；CLI-first→later MCP 在 CLI 已是产品时成立 | ACCEPT | 默认 | 常见复合两行 |
| D7 | MCP+companion skill：单靠工具名不够；skill 放流程/默认/好输出 | ACCEPT | 默认 | 表行 + Plugin/Companion 分工 |
| D8 | Plugin 是打包单元（MCP+skill±commands），不是第三份逻辑 | ACCEPT | 默认 | Plugin 行 + 分工表 |
| D9 | Skill 对 core 是说明/虚线依赖，不 import、不复制业务 | ACCEPT | 默认 | Companion 分工（SendKit） |
| D10 | 多宿主：一份 canonical + 薄投影；禁止每宿主 fork 正文 | ACCEPT | 默认 | 多宿主投影行 + Stress |
| D11 | 每个暴露 core 的表面要点名 owner；无主缺陷 | ACCEPT | 启发式 | 铁律「表面有主」 |
| D12 | Day-1 全量 monorepo 四包+远程 MCP+多 marketplace = 范围膨胀 | ACCEPT | 默认 | MVP 切复合反例 |
| D13 | Skill+scripts/hooks：判断 vs 机械门禁；事件名交 skillware | ACCEPT | 默认 | 表行 + 邻域 |
| D14 | Core 不含 process.exit / MCP SDK / TTY（适配器职责） | ACCEPT | 默认 | Companion 分工 Core 行 |
| D15 | 「本地壳 Agent 往往 CLI+skill 最短；MCP 在消费者已期望 MCP 时再加」 | ACCEPT | 启发式 | CLI-first / MCP 行备注 |
| D16 | per-client stdio vs daemon、MCP Apps UI、OAuth 细则 | REJECT | — | 实现/安全海拔 |
| D17 | agentic-bundle/skillcp 的 merge/uninstall 算法与路径表 | REJECT | — | 宿主投影百科 |
| D18 | npm bin/tsup 脚手架菜谱 | REJECT | — | 实现模板 |
| D19 | 窄 job / 二次调用阈值 | DEFER | — | → R3 / R4 |
| D20 | 跨表面契约 CI gate 的具体断言 | DEFER | — | → skillware/delivery；本页只要求「写进 handoff」 |

## Fork test

去掉 Claude/Cursor/Obsidian/npm/Bun 名后：one core、thin adapters、一路径 MVP、companion 教用法、plugin 非逻辑仓仍成立 → **generic**。无 `providers/`。

## Negatives / 邻域

- 未改 R1 `surface-classes` 主类合同（只被本页引用）  
- 未蒸进 `cn-product`  
- 未复制 `cn-sw-runtime-surface` 选项表  
- `anti-patterns` 补复合相关行

## 已落地摘要

重写 `references/compound-surfaces.md`：Clarify、铁律、复合顺序表、Companion/Plugin 分工、MVP 切复合、Stress/Don't。  
过程：本 Validate + `sources-r2.md` + `visited-urls-r2.md` + `claims-r2.jsonl`。
