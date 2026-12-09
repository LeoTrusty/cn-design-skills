# ARTIFACT-CONTRACT — 落盘与机检合同

> **tier:** unmanaged · 本目录附属  
> **对齐:** [scaffold-draft.md](../lx-ai-dev-periphery/scaffold-draft.md) · [cn-ai-dev-dev-flow-provenance.md](../../design/cn-ai-dev-dev-flow-provenance.md)  
> **原则:** 一 change-id 一目录；进度以落盘 + 脚本 exit 为准，不以聊天为准。

## 产物根

建议路径：`.lx/<change-id>/`（名可改；原则不变）。  
`change-id`：短、稳定、可检索（日期+主题或 router 给出的 id）。

## 阶段文件表（首版最小集）

| 文件 | 何时必须存在 | 最小内容 | 谁写 |
|------|--------------|----------|------|
| `meta.md`（或 frontmatter） | 开场后 | 意图、主类型、OOS、自治档位、禁止 auto-ship | 编排器 |
| `impl-spec.md` | iterate/hotfix 进实现前 | AC 簇绑 `flow-id`；OOS；契约 SoT 指针 | `impl-spec` 驱动后落盘 |
| `slices.md`（或 `tasks.md`） | 切片后 | 原子片、依赖、检查点、并行写集说明 | `task-slice` |
| `verification.md` | 声称 built 前 | 行：`check \| status \| citation`；总判 PASS/FAIL/UNVERIFIABLE | `verification` |
| `review.md` | 声称 ready-for-PR 前 | L 级、发现、是否独立验、verdict | `code-review` |
| （可选）`research.md` / `align.md` / `wave.md` | 对应类型 | 类型产物摘要 + 停条件 | 对应 skill |

Research 轨默认 **不**改主分支业务码；产物仍落 `.lx/`。

## 不可砍字段

| 字段 / 纪律 | 说明 |
|-------------|------|
| `check \| status \| citation` | citation = 命令+exit 或产物路径 |
| AC ↔ `flow-id` | 规格与 Map 可跟踪 |
| Plan ≠ evidence | `planned` 不得改名为 `executed` |
| `UNVERIFIABLE` | 不可跑则标明；不得当 PASS |
| 写点 A/B/C 范围 | 只改触达 Flow / Status·ADR / 政策句 |
| 作者 ≠ 验方 | `review.md` 须声明独立与否 |
| 重试帽 | 默认 ≤2；抬帽须显式 |

## 可砍（首版）

- `opened-from?` / 空契约列强行填满  
- 全仓 ADR 树、generated 索引  
- changelog 冒充 decision  
- 多文件 CONSTRAINTS 拆分  
- 平台级 UI / 多 CLI 矩阵

## 瘦壳（仓级，非每轮）

| 文件 | tier 角色 | 写点 |
|------|-----------|------|
| `AGENTS.md` / `CONSTRAINTS.md` | standing 瘦壳 | C（政策真变） |
| `docs/MAP.md` | index | A（verify 后触达 Flow） |
| `docs/STATUS.md` | index | B |
| `docs/adr/` | decision | 难逆才写 |

Map 最小行：`flow-id \| … \| anchor`；**无锚不加句**。契约 / 测试以代码 SoT 为准，Map 不手抄 OpenAPI。

## 机检（`scripts/check-run-artifacts`）

建议断言（实现时可分阶段）：

1. 当前阶段约定文件存在且非空、无 `TODO_PLACEHOLDER` 类占位（团队可配置黑名单）。  
2. 若宣称 `built`：`verification.md` 存在且总判不是「口头绿」。  
3. 若宣称 `ready-for-PR`：`verification` PASS（或具名 waive）+ `review.md` 且独立验为真。  
4. `meta` 含禁止 auto-ship（或显式稀有政策指针）。  
5. FAIL → 修理 ≤ retry cap → 停或具名 waive；**禁止**改 checker 变软通过（见 [FORBIDDEN.md](./FORBIDDEN.md)）。

## 与三事实对齐

| 落盘状态 | 可声称 | 不可暗示 |
|----------|--------|----------|
| 阶段文件写完 + agent 停 | 执行结束 | 测过 / 可合入 |
| verification PASS + citation | 验证结果 | 用户已验收 / 已上生产 |
| 人明确接受产物 | 用户验收 | 把红测改口成绿 |
