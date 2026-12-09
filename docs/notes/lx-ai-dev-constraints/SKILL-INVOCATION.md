# SKILL-INVOCATION — 裸 skill 名驱动合同

> **tier:** unmanaged · 本目录附属  
> **前提:** 消费方已安装完整 `cn-ai-dev` pack；宿主能按 skill 名加载正文。  
> **禁止:** 在 lx 内复制 / 改写 / 摘要冒充各 `SKILL.md` 长文作为执行真源。

## 原则

1. **Invoke by bare name** — 只引用 `cn-ai-dev-*`（及按需兄弟 pack 裸名）；禁止相对路径依赖其他 pack 源码。  
2. **编排器可薄** — lx 宿主命令负责：开 artifact 目录、调公共前缀、按类型挂配方、跑 checker、停在约定档位。  
3. **正文以磁盘 skill 为准** — 会话里不得「凭记忆改合同」；不确定就重新 load skill。  
4. **Heading provenance** — 定稿/阶段报告标题标 owning skill（对齐 pack overlay）。

## 推荐行为环（钉死）

```text
人：一句话意图 + 自治档位（默认 ready-for-PR）+ 禁止 auto-ship
        ↓
机：cn-ai-dev-change-router          # 主类型唯一；混意图串行
        ↓
机：cn-ai-dev-project-context         # 读点 R0；缺壳则最小补或转 align
        ↓
机：cn-ai-dev-autonomy-contract       # 预算表 · 人闸 · 读写点
        ↓
机：按类型分支（见下）
        ↓
机：cn-ai-dev-verification            # R3 → 写点 A；落盘 verification
        ↓
机：cn-ai-dev-code-review             # R4 → 写点 B；落盘 review
        ↓
人：PR / 验收；上线另开 delivery
```

lx 在每阶段前后：写 `.lx/<id>/` 对应文件 + 跑 `check-run-artifacts`（见 [ARTIFACT-CONTRACT.md](./ARTIFACT-CONTRACT.md)）。

## 类型 → 默认配方（摘要；细表以 skill 为准）

| 主类型 | 典型 invoke 链（在公共前缀之后） |
|--------|----------------------------------|
| iterate / hotfix | `impl-spec` → `task-slice` → `impl-loop` → verify → review |
| research | `research`（默认停；提升另开） |
| align / 漂移红 | `brownfield-align`（+ 必要 `decision-docs`） |
| refactor | `refactor-wave` → slice / loop |
| greenfield | `bootstrap`；MVP 糊 → **唤起** `cn-product-design` |

混意图：**串行拆段**，禁止融成无限并行跑。

## 公共前缀（凡动代码或宣称 built）

必须：`cn-ai-dev-project-context`（R0）→ `cn-ai-dev-autonomy-contract`。  
未完成 R0（或必要 R1）→ **禁止**进入 `impl-loop`。

## 宿主命令建议（lx 实现面）

| 命令意图 | 最少动作 | 默认停 |
|----------|----------|--------|
| design / iterate | router + 前缀 + 类型配方；开 `.lx/<id>/` | 当前阶段或 ready-for-PR |
| verify | load `verification`；写 verification.md；跑 checker | FAIL / UNVERIFIABLE 不放行 |
| review | load `code-review`；写 review.md；声明是否独立验 | 未独立则不可称 merge-ready |
| continue | 读 autonomy stop-after / 预算；过 R5 | 不得静默抬 retry / 降档证据 |
| ship / deploy | **默认不提供**；若有则强制链 delivery + 不可逆确认 | — |

## 糊了就停（链出，不本地发明）

| 症状 | 动作 |
|------|------|
| 范围 / MVP / 拒做不清 | 停；`cn-product-*` |
| 接口 / 一致性 / 端架构糊 | 停；对应 `cn-*-design` |
| 合入后发版 / CI 拓扑 | ready-for-PR 之后；`cn-delivery-*` |
| 文档↔代码漂移 | `brownfield-align`，先对齐再加速 |

## 反模式

- lx `skills/` 下复制一整份 `cn-ai-dev-*` 并「本地改良」当真源  
- 用 scenarios / philosophy 摘要代替 load skill  
- 宿主一步「从意图直接到 merge」跳过 router / R0 / verify / review  
- 引入打回上游 DAG / 人闸三动作菜单（引擎语义，已 REJECT）
