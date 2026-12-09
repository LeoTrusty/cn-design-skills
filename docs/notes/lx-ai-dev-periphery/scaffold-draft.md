# `./lx-ai-dev` 骨架草案（未落盘）

> **tier:** unmanaged · 本目录附属  
> **状态:** 设计草案；约定输出路径为 `./lx-ai-dev`（相对消费方工作区或本仓旁）。**本文件不创建该目录。**  
> **定位:** 外围插座，**不是**再蒸一套 `cn-ai-dev-*` 百科。内核纪律链裸 skill 名；产物与脚本住在 lx。

## 定位边界

| 是 | 不是 |
|----|------|
| 装得上、跑得稳、链得出的试点/模板 | AI 研发平台 UI |
| 固定落盘 + 机检 + 阶段入口 | 九角色全自动到生产 |
| 消费 `cn-ai-dev-*` + 按需链兄弟 pack | 把 product / FE / BE 正文搬进 lx |
| 默认停在 ready-for-PR | 默认 auto-ship |

Ownership 仍以 `meta/OWNERSHIP.pack.md` 为准：产品 → `cn-product-*`；架构热点 → `cn-*-design`；上生产 → `cn-delivery-*`；可安装产品壳 → `cn-skillware-*`（P2）。

## 建议目录树

```text
lx-ai-dev/
  AGENTS.md · CONSTRAINTS.md       # standing 瘦壳
  docs/MAP.md · STATUS.md          # index
  docs/adr/                        # decision（可选；难逆再生）
  .lx/<change-id>/                 # 本轮 artifact（类 boss `.boss/`）
    impl-spec.md
    slices.md                      # 或 tasks.md
    verification.md                # citation 流水
    review.md                      # 独立审阅结果
  scripts/
    check-run-artifacts.*          # 阶段必有文件 + 非空/无占位
    # 可选：evidence / path-allowlist（对齐 agent-skills / rstack）
  commands/ 或宿主薄入口           # iterate / verify / review …；禁默认 ship
  # skills/ 仅薄壳或文档说明如何安装 cn-ai-dev；禁止复制长文
  simples/ 或 README 试点故事      # P3
```

产物根名 **`.lx/`** 可改；原则是：**一 change-id 一目录，进度以落盘为准。**

## 文档字段（够用即可，可砍）

对齐 [cn-docs-protocol-dev-flow-doc-types.md](../../design/cn-docs-protocol-dev-flow-doc-types.md) 与 [cn-ai-dev-dev-flow-provenance.md](../../design/cn-ai-dev-dev-flow-provenance.md)：

| 产物 | tier | 何时写 | 二次开发注意 |
|------|------|--------|--------------|
| Constitution（AGENTS / CONSTRAINTS） | standing | 写点 C / bootstrap | 政策真变才动；机检能兜的不写散文 |
| Map | index | 写点 A：verify 后只改触达 Flow | 最小行：`flow-id \| … \| anchor`；**无锚不加句** |
| Status | index | 写点 B | 当前片 / 风险；勿写实现游记 |
| ADR | decision | 难逆才写 | `decision_root` 可后配 |
| `.lx/<id>/*` | artifact | 每阶段 | 轮次合同与证据；≠ 升格 protocol |
| 契约 / 测试 | 代码 SoT | 契约先于实现 | 文档只链；Map 不手抄 OpenAPI |

**可砍（首版）：** `opened-from?` / `contract?`（无契约先空着）、全仓 ADR 树、generated 索引、changelog 冒充 decision、多文件 CONSTRAINTS 拆分。

**不可砍：** `check \| status \| citation`；AC 簇绑 `flow-id`；写点 A/B/C 范围；作者 ≠ 验方；`UNVERIFIABLE` 不放行；Plan ≠ evidence。

## 推荐行为环（实现时钉死）

1. **开场：** 一句话意图 + 自治档位 + **禁止 auto-ship**。  
2. **公共前缀：** `project-context`（R0）→ `autonomy-contract`（凡动代码 / 宣称 built）。  
3. **对称环：** `R0[/R1] → R2 → R3 → 写点 A → R4 → 写点 B`。  
4. **built：** 命令 + exit / 产物路径；否则 `UNVERIFIABLE`。  
5. **机检：** `scripts/check-run-artifacts` FAIL → 修 ≤2 轮 → 停或具名 waive。  
6. **独立验：** 子 agent 或「重读磁盘再判」；报告写明是否独立。  
7. **糊了就停：** 范围 → `cn-product-*`；架构热点 → `cn-*-design`；发版 → `cn-delivery-*`。handoff 字段薄写回 Map/规格，不复制域正文。

## 优先吸收 / 刻意不做

| 吸收（机制） | 来源 |
|--------------|------|
| 落盘 + checker + 独立 verifier | boss-skill |
| 生命周期命令 + 路径 allowlist 机检 + auto 一闸 | agent-skills |
| worktree / 隔离 + 证据脚本 + 有界循环 | rstack |
| Think/Review/Change/Verify 与 Stop Conditions | arcforge |
| 快车道 vs 全深度；配置升级幸存（P2） | BMAD / skillware |

| 刻意不做 |
|----------|
| PM→Architect→UI→…→Deploy 九角色默认全管道 |
| 默认 `/ship --deploy` / 无人值守上生产 |
| 在 lx 或 `cn-ai-dev/skills` 下长出假 product / 假 backend |
| 未试点先做大而全「AI 研发平台」 |
| 把蒸馏 `docs/distill/sources-*` 当日常开发纪律 |

## 建议落地顺序（二次开发 checklist）

```text
1. 建 ./lx-ai-dev 瘦壳（AGENTS / CONSTRAINTS / Map stub / Status）
2. 约定 .lx/<change-id>/ 文件表 + check-run-artifacts
3. 宿主：至少 iterate（或 design）+ verify + review；默认停 ready-for-PR
4. 链装 cn-ai-dev（+ 按需 product/frontend/backend）；禁止复制 SKILL 长文
5. 选棕地试点跑一条：router → … → ready-for-PR
6. 复盘人闸：是否只在开场 / 歧义 / 不可逆 / 验收
7. （可选）P2 skillware 壳；P3 simples + 度量
```

## 相关链

- 缺口与五仓对照 → [gap-vs-peers.md](./gap-vs-peers.md)  
- 二次开发防偏离合同 → [../lx-ai-dev-constraints/](../lx-ai-dev-constraints/)  
- 目录索引 → [README.md](./README.md)  
- 官方落地路线 → [`packs/cn-ai-dev/docs/landing-roadmap.md`](../../../packs/cn-ai-dev/docs/landing-roadmap.md)
