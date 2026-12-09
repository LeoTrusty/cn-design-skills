# Anti-patterns

闸门页：短表可扫；按主题分组。每条含 **正确做法**；标 `EVAL` 的优先进 `cn-skill-evals` 陷阱题。

成功指标提醒：**读集变小**。下列扩写/灌读类一律反向。

## A. 升格 / ingest

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| 未 ingest 的 md 当协议面 `EVAL` | 读集污染、无归属 | unmanaged 直至升格 |
| 文件落在 protocol_roots 内就当已升格 `EVAL` | 路径副作用绕过四条件 | 目录≠升格；ledger + 人闸 |
| 愿望清单 / roadmap 当 protocol | 假当前态 | first-green：有行为证据再 promote |
| 删 standing 条因「短好看/没踩坑」 | 丢行为约束 | 仅错 / 已机检拦住 / 仲裁 / 人批 |

## B. 生命周期 / 图

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| Bootstrap 写满 architecture 百科 `EVAL` | 必飘 | scaffold 只 P0 |
| AI init 同回合灌全仓神图进 standing `EVAL` | Day-1 假协议 | scaffold→绿→thin promote；`diagram-policy` |
| 生成图手改 / 进 standing | 双真源、上下文炸 | generated + 链；定向图才薄升格 |
| 约束只活在 mermaid、无条文 | 图挂则行为失约束 | 先抽可引用条目 |

## C. 真源 / align

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| 用协议文盖过测试/OpenAPI `EVAL` | 真源倒置 | align 以代码/机检为准 |
| 漂移时只读旧散文、不看代码 | 对齐假完成 | changing-read「漂移」行：standing+嫌疑+机检 |
| 手改 generated 目录「先过 review」 | 双真源 | 重跑生成；禁手改 |

## D. Changing → Read / 渐进

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| 未定 Changing 打开全部 protocol `EVAL` | 读集爆炸 | 先定脏层；按 `changing-read` 命中 |
| Review 凭记忆、不经读表 | 漏 owning 页 | 先表后 diff（deepseek 同构） |
| 开场灌 artifact 定稿「方便全面」`EVAL` | 渐进失败 | R0 = standing + 触达 Map |
| **Consume** pack 却预读 `docs/design` / 全积木 `EVAL` | 用读集污染 | scenarios（+迷路 architecture）；skip artifact/distill |
| **Edit** 单 skill 却灌整 pack docs `EVAL` | maintain/edit 未分 | 只读该 SKILL+一层 refs+OWNERSHIP 行 |
| 无锚点编造 Map 行凑完整 | 假地图 | 空表或转 align/补壳 |
| Map 无 **read when** / 描述含糊导致乱开 | 路由合同失效 | beachhead 一行 read when；先改描述 |
| Map 登「每个微服务/全仓目录游」 | 索引变百科 | 1–3 beachhead；子孙链 owning |
| 为调研把 notes/design/intro/distill 登 Map `EVAL` | 污染触达；R0 变百科 | Research 读集 = unmanaged∪artifact；Map 只登做事触达（`changing-read`） |
| 仅靠文档路由保证安全/预算 Forbidden | 软控制可漏 | 层 0 机检/hooks/人闸兜底（`progressive-disclosure`） |
| 为用/改建 `docs/read` 与 `docs/write` 双树 | 双写 | Changing 意图列分流 |

## E. 配置 / 预算 / 结构

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| 配置关掉预算或人闸 | 治理空壳 | Forbidden（`config-min`） |
| 静默涨 budget 顶掩盖超限 `EVAL` | 读集继续膨胀 | relocate→condense→显式涨顶+理由 |
| Optimize 以「覆盖率」扩写 `EVAL` | 与成功指标相反 | relocate/demote；token↓ |
| 每个布尔「要不要图/双语/渐进」做成配置 | 开关爆炸 | 政策页；少键路径配置 |
| toml 有 `research_globs` 但 resolve 不吐 / 硬编码忽略 `EVAL` | dead key | resolve **必须**吐出；空数组=回退 unmanaged∪artifact；消费方只读 resolve |
| references 深树 | 违反一层披露 | 扁文件，SKILL 直链 |
| `docs/distill/*` 当 standing | 过程稿进读集 | 只升 ACCEPT 进 references |

## F. 归属 / 编排错位

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| 文档政策蒸进 `cn-ai-dev` 正文 `EVAL` | 抢实现环、百科化 | 政策本 steward；ai-dev 只链/消费 |
| 把本 skill 当 skillware-design 跑 | 错编排器 | 短环 + references |
| 双写同一事实到 pack 与 steward | 漂移 | 一归宿，别处链接 |
| 域 scenarios 与仓库 protocol_roots 糊成一棵可被冲掉的树 | 升级/自定义打架 | 路径表分开；pack 公开面归 pack |
| 在 changing-read 重写 R0–R5 状态机 | 双 owner | 只定文档类读集；时机归 ai-dev |
| 写点 A/B 当 `promote` 完成 `EVAL` | 静默升格、假协议 | index/Status/ADR ≠ 升格；promote+人闸 |
| runbook / onboarding 进 standing「方便新人」`EVAL` | 读集炸 | 见 `tiers` 常见种类；教程 unmanaged |
| 缺 ADR 树 / 空 `decision_root` 报 Scaffold gap `EVAL` | 逼 Day-1 百科 | 缺文件≠gap；难逆后再养 |

## G. 规范术语 / term-canon

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| standing / AGENTS 粘贴全 glossary `EVAL` | 读集炸、违反渐进 | standing 最多一行指针；正文在 term home |
| glossary 路径上有文件就当已升格 `EVAL` | 目录≠升格 | ledger + 准入 + 人闸（`term-canon`） |
| 以「覆盖率/更专业」无限加词 `EVAL` | 第二百科 | 准入四条件；optimize=变少变准 |
| 概念表与译法表双写定义 `EVAL` | 双 home | 概念 vs terminology 分家；只链 |
| 把 steward `surface-terms` / `term-canon` 协议页当业务词库 | 抢归属、蒸错面 | 业务词条只进目标仓 term home |
| 日常改代码预灌全术语表 | Changing 失败 | 仅命名仲裁行打开（`changing-read`） |

## 使用

- **classify / ingest / promote：** 先扫 A + F（术语升格加 G）。  
- **scaffold / optimize / 图：** 扫 B + E。  
- **align / review 挂载：** 扫 C + D。  
- **术语表胖 / 命名冲突：** 扫 G + `term-canon`。  
- 落 evals：优先所有标 `EVAL` 的行（with-skill 应 reject 或纠正）。
