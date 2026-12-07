---
name: cn-ai-dev-project-context
description: >
  Create, refresh, or audit lean project agent context: Constitution
  (AGENTS/CONSTRAINTS), Map (business/code path skeleton with Surfaces), Status,
  History (ADR index). Surface ≠ route — include route-state, modals, jobs, APIs.
  Prefer small, behavior-changing, code-first rules. Use for onboarding agents or
  before large brownfield client/app (Web/Mobile/Desktop/mini-program) + BE changes.
---

# Project context (lean)

Give agents **just enough durable context** to change behavior safely.
Four roles — **one fact, one owner**. **Code/contracts are truth; docs are index.**

## When

- First touch of a brownfield repo in an AI-dev session  
- Context feels stale vs code  
- User asks for AGENTS.md / CONSTRAINTS / "业务大概链路" / 防文档漂移  
- Before high-autonomy runs  
- Multi-repo old business: need a shared Flow map  

## Doc roles

| Role | Typical artifacts | Writes | Must not contain |
|------|-------------------|--------|------------------|
| **Constitution** | `AGENTS.md`, `CONSTRAINTS.md` | Invariants, bans, quality bars, tool policy | Feature roadmaps, long architecture essays, directory tourism |
| **Map** | `docs/MAP.md` (+ per-repo `MAP.local.md`) | Beachhead **Flows** + **Surfaces** + anchors | Full tree, generated API catalogs duplicated by hand |
| **Status** | `STATUS.md` or ticket header | Current slice, open risks, blockers | Historical changelog |
| **History** | ADR index / `doc/adr` | Links to decisions | Duplicate rationale already in ADRs; glossary |

**Lean AGENTS (BMAD):** only what code cannot express — policy, non-obvious commands, divergences from ecosystem defaults, evidenced pitfalls, cross-component invariants.  
**Exclude:** stack laundry lists, commands already in package.json/Makefile/CI, pasted code, volatile facts.

### Refresh ledger（adopt/refresh 必出）

已有指令是 baseline，不是可丢弃草稿。每条独立指令进 ledger：`retain | rewrite | relocate | automate | delete`（起步 retain/rewrite），带理由与证据。

**delete 仅四由**：(1) stale/错且点名证据 (2) 已被 hook/lint/CI **真正拦住**（同主题工具≠enforce）(3) 有害或互斥且已仲裁 (4) **人逐条批准**。  
非理由：简短好看、最近没踩坑、agent 能自己推、仅「仓里别处能搜到」。  
能机检 → 优先 **automate**（检查上线前 prose 仍 retain）。  
**Pitfall** 只收**观测到的** agent 失误；「最近没踩」≠可删。  
提案须给人看：**完整新块 + 结算 ledger**（只给替换文=藏删除）。

### Code-first truth ladder

| Priority | Source of truth | Doc may only… |
|----------|-----------------|---------------|
| P0 | Tests, OpenAPI/Proto/AsyncAPI, migrations, flags | Link anchors |
| P1 | CI-generated indexes (routes/ops) | Never hand-edit |
| P2 | Map / Status / thin AGENTS | Index + discipline |
| P3 | ADR | Hard-to-reverse why |
| P4 | Long README / wiki essays | Default: do not maintain |

Conflict: prefer **machine-checkable** evidence (code/tests/config/git); record disagreement — do not invent narrative to win.

## Surface ≠ Route（应用端 Client + BE 同构）

**应用端（Client）** = Web / Mobile / 桌面 / 小程序 / 嵌入式壳等一切直接服务用户的客户端（常称 C 端；含内部桌面工具）。  
**不要**用「前端」「手机端」当唯一总称——二者只是常见落地形态。

**Surface** = 用户可感知或系统可验收的一步（可无独立 URL）。  
主链上的 **modal / sheet / 同路由状态 / 权限框 / job / webhook** 与「整页/整窗」**同级**——禁止因「像次要 UI / 后台任务」降级。

| `kind` | 侧 | 含义 | 典型形态 | 锚点例子 |
|--------|----|------|----------|----------|
| `route` | 应用端 | 独立路由/屏/窗 | Web 页、App 屏、桌面 Window | path + 文件 |
| `route-state` | 应用端 | 同路由/同屏/同窗状态步 | onboard、向导、多步表单 | 父路由 + state/step |
| `modal` / `overlay` | 应用端 | 弹框/抽屉；**一势关掉的本地层** | Dialog、Popover、临时面板 | 组件 + `opened-from` |
| `sheet-dest` | 应用端 | 可分享/可 deep link（或等价外链）的半屏/**二级目的地**（≠ overlay） | Mobile sheet、桌面可链子页 | nav dest + entry URL |
| `permission` | 应用端 | 系统/应用权限提示步 | 相机/通知/麦克风；Web 权限提示 | 触发点 + deny 路径 |
| `deep-link` / `push-entry` | 应用端 | 冷启动/唤起后的延迟入口；与 auth gate 同级 | App link、通知、桌面协议唤起、小程序 scheme | URL scheme / payload |
| `lifecycle` | 应用端 | 冷/热/杀进程/挂起恢复影响主链时 | 移动端为主；桌面挂起/重开同类 | restore 入口锚点 |
| `offline` / `outbox` | 应用端 | 读缓存 / 写队列 / 真同步（标意图） | 移动离线；桌面/Web 弱网队列 | sync 模块 + 「不可丢?」 |
| `api` / `rpc` | BE | **单一机检契约真源**上的操作 | — | operationId / proto |
| `event` | BE | 异步消息步 | — | topic + schema 所有权 |
| `job` / `admin` / `webhook` / `cli` | BE | 第二写入/入口路径（漏登=缺陷） | — | cron / handler |
| `migration` | BE | schema/数据演进面 | — | 迁移文件 + 共存窗口说明 |
| `invariant` | 跨侧 | 钱/PII/鉴权等 | — | 测试锚点 |

Map 行最小字段：`flow-id | step | kind | critical? | repo | anchor | opened-from? | contract?`

### BE 合同纪律（登记义务，非选型百科）

- 跨 FE–BE **一个**可机检契约真源（OpenAPI/Proto/AsyncAPI…）；wiki/mock/实现旁路并列 = 漂移  
- 契约变更：**先改权威 artifact → regenerate → 实现**；禁止实现先行事后补合同  
- Async 表面举证五元意图（producer 耐久、consumer 效果+幂等、ack、lease/重投、歧义对账）——配方链 `cn-backend-*`  
- 迁移：expand→共存/backfill→切换→contract；**漏登 job/admin 写入路径 = 漂移**；深写链 `cn-backend` / delivery  

### 应用端登记纪律（非各端设计百科）

- Beachhead 至少扫：lifecycle 恢复、deep-link/push/协议唤起、permission、sheet-dest vs overlay、offline/outbox（按平台有则登）  
- Permission denied / offline / empty / error 与 happy path **同级**  
- Web 深写 → `cn-frontend-*`；原生/跨端深写 → `cn-mobile-*`；此处只登表面 + 证据义务  
- 桌面/小程序无独立 pack 时：仍用同一 Surface 表；how 链最接近的应用端 pack 或 ADR  

跨 N 仓：一份 **业务 Map** + 各仓 **薄 overlay**。禁止每仓复制散文；禁止手抄整份 OpenAPI 进 Map。

## Options

| Option | Use when | Avoid when |
|--------|----------|------------|
| **Refresh from evidence** (default brownfield) | Repo exists | Inventing Map from wishlists |
| **Bootstrap minimal** | Greenfield **seed only**（骨架仍归 `cn-ai-dev-bootstrap`；本 skill 管角色与 lean 规则） | Copying another product's AGENTS；代替 bootstrap 选型 |
| **Module-local overlay** | Large monorepo / multi-repo | Duplicating global ADRs everywhere; every page forced AGENTS |
| **Audit-only** | Suspected drift | Rewriting Constitution mid-hotfix |

## When docs are read（默认开场）

本 skill 是防飘文档的 **默认读者（读点 R0）**：变更会话在 router 之后、实现之前必须加载。  
漂移专项对齐 → `cn-ai-dev-brownfield-align`（R1）。完整读/写点表 → `cn-ai-dev-autonomy-contract`。

## When docs update（触达才写）

| Signal | Update | Skip |
|--------|--------|------|
| Structure / ownership / navigation / surface 增减 | Map（仅触达 Flow） | Untouched Flows |
| Health / blocker / deletion zone | Status | — |
| Hard-to-reverse decision | History/ADR | Ordinary commits |
| Policy / ban change | Constitution（极少） | Feature explanations |

No anchor → **do not add** the sentence. Untouched Flow → **no drive-by rewrite**.

## Required output

1. Role inventory: exists / missing / stale  
2. **Map skeleton**: 1–3 beachhead Flows; Surfaces with kinds (incl. modal/route-state); anchors  
3. Constitution deltas that **change agent behavior**  
4. Non-goals for this context pass  
5. History pointers only (no pasted ADR bodies)  

## Quantify (context health)

| Signal | Healthy | Smell |
|--------|---------|-------|
| Constitution | One screen of must-rules | Novel-length AGENTS |
| Map flows | 1–3 beachheads | Every microservice drawn |
| Critical modals/sheets/permissions | Listed on journey | "只是个弹框/权限" omitted |
| BE second paths | job/admin/webhook on Flow | Only HTTP handler mapped |
| Contract SoT | One machine-checkable artifact | Wiki + mock + code diverge |
| Drift checks | Claims cite paths/tests/ops | "大概微服务" no anchors |

## Decision shape

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Lean Map over full tree | Tokens + focus | Misses rare modules | Changes repeatedly land unmapped |
| Surface≠route | Catches onboard/modal/job | Slightly more Map rows | Pure static multi-page only |
| One contract SoT | Stops FE/BE dual truth | Discipline cost | Single-process toy apps |
| Code-first ladder | Stops dual prose | Docs feel thin | Onboarding fails without why → ADR |

## Anti-patterns

- Pasting `tree` / entire README as context  
- Mixing schedules + ADRs + glossary in one file  
- Treating modal/route-state/permission/job as unimportant by default  
- Hand-maintaining OpenAPI duplicates in Map  
- Mapping only HTTP and forgetting job/admin/webhook writers  
- Silent AGENTS prune without ledger / delete grounds  
- Full PRD inside AGENTS (→ `cn-product-*`)  
- API/pagination/storage encyclopedias (→ `cn-backend-*`)  
- Lifecycle/offline trade-off matrices (→ `cn-mobile-*`)  
- UI aesthetics encyclopedias (→ `cn-frontend-design`)  

## Distill notes

- Local: ECC living-docs / contract-first / change-impact; arcforge async/migration entry maps; BMAD state matrices; cn-mobile link-out boundaries  
- Web: OpenAPI drift / CDC / contract-testing SERP (~940 URLs, see `docs/distill/*be_mobile*`) — raw not authority  
- **REJECT** mandatory Pact/Kafka/Prisma stacks; keep "one SoT + second-path registration"  
