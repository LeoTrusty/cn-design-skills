# cn-skillware 用法与文档架构

> 给**使用者 / 维护者**看：本 pack 自定义了怎样的输入→输出链路，文档各放哪、别人从哪发现。  
> 产品定稿里的 Surface / Disk 图仍由 `cn-sw-architecture-diagram` 画；本页是 **pack 自身导航架构**。

## 1. 一句话

**场景开口（需求级）→ 编排器出定稿（合同级）→ 再 scaffold MVP 包。**  
MVP / OOS / 六块合同是**定稿义务**，不是开口门槛。

## 2. 总览图

```mermaid
flowchart LR
  subgraph discover [发现入口]
    R[pack README]
    G[GUIDE]
    S[scenarios.md]
  end

  subgraph input [输入 · 本 pack 自定义]
    Light[轻开口可粘贴块]
    Heavy[重开口 simple_prompt B]
  end

  subgraph run [运行]
    Cmd["/design-skillware"]
    Orch[cn-skillware-design]
    Blocks[cn-sw-* 积木]
  end

  subgraph output [输出]
    Design["docs/design/*.md 定稿"]
    MVP[出厂包 + custom/产物三分]
  end

  R --> G
  R --> S
  G --> S
  S --> Light
  G --> Heavy
  Light --> Cmd
  Heavy --> Cmd
  Cmd --> Orch
  Orch --> Blocks
  Blocks --> Design
  Design --> MVP
```

### 产品壳积木（编排器组合面）

```mermaid
flowchart TB
  O[cn-skillware-design]
  O --> Req[requirements-scoping / scaling-evolution]
  O --> Sur[runtime-surface]
  O --> Det[determinism-boundary]
  O --> Or[orchestration / routing-catalog]
  O --> Art[artifact-truth / config-overlay]
  O --> Prog[progressive-load]
  O --> Auth[authority-review]
  O --> Ver[verification-stack]
  O --> Pkg[packaging-release / host-adapter]
  O --> A[architecture-diagram]
```

### 与相邻 pack 的位置

```mermaid
flowchart LR
  SW[cn-skillware<br/>可安装产品壳] -.-> AG[cn-agent<br/>应用内协议]
  SW -.-> AID[cn-ai-dev<br/>改代码工作流]
  SW --> Simple[simples/ashare-research<br/>落地样例]
```

定稿级 Surface / Disk 图仍 invoke `cn-sw-architecture-diagram`；工作定稿见 [design/](./design/)。

## 3. 文档分层（别找错目录）

```text
packs/cn-skillware/
├── README.md                 ← 安装 + 入口 + 「先读 scenarios」
├── docs/
│   ├── architecture.md       ← 本页：用法架构
│   ├── scenarios.md          ← 【调用说明书】轻开口场景集 ← 别人最该找的
│   ├── GUIDE.md              ← 地图 + 最小路径
│   ├── philosophy.md         ← 为何可配置 / 脚本优先
│   ├── guide/                ← 特性 / 配置三分 / 定稿→MVP / 高级
│   ├── design/               ← 【定稿 SoT】产出落这里；不是开口作业簿
│   │   ├── simple_prompt.md  ← 评测用轻 A + 投研重 B
│   │   └── *.md              ← boss / ashare 等定稿
│   └── distill/              ← 维护者校验
├── skills/                   ← cn-skillware-design + cn-sw-*
└── commands/design-skillware.md
```

| 层 | 文件 | 谁读 | 不是什么 |
|----|------|------|----------|
| 调用说明书 | [scenarios.md](./scenarios.md) | 任何人开口前 | 不是定稿、不是仓级 API |
| 用法架构 | 本页 | 迷路时 | 不是某产品 Surface 图 |
| 操作地图 | [GUIDE.md](./GUIDE.md) | 跟最小路径 | 不重复积木全文 |
| 理念 | [philosophy.md](./philosophy.md) | 为什么 | 不写逐步命令 |
| 定稿产出 | [design/](./design/) | 设计结果 / settled | **不**放日常轻开口集 |
| 积木合同 | `skills/cn-sw-*/SKILL.md` | Agent 真读 | 使用者不必先啃完 |

## 4. 输入 vs 输出（防混）

```mermaid
flowchart TB
  subgraph you [你提供]
    A["要做什么 / 怕什么假完成"]
    B["大致阶段或痛点"]
    C["宿主偏好 / 具名不做"]
  end

  subgraph skill [skill 补全并写入定稿]
    D[产品主类 + MVP 2–4 + OOS]
    E[Surface / Determinism / DAG]
    F[Config 三分 / Tier / Host matrix]
  end

  you --> skill
```

- **自定义在本 pack：** 开口约定、场景表、定稿落点、`update→setup` 叙事——以 `scenarios` + `GUIDE` + `design` 为准。  
- **不是**仓级 `docs/protocol/`；仓级 `docs/intro/*/modules/skillware/` 只做**链接桩**，禁止在此复述正文。

## 5. 别人「找不到」时的硬入口（按优先级）

1. **README → Docs 第一条链到 scenarios**  
2. **GUIDE 最小路径第 1 步 = 复制 scenarios**  
3. **`/design-skillware` 空参时提示去 scenarios**  
4. **`cn-skillware-design` First action 点名 scenarios 为输入样例**

## 6. 设计完成后

定稿 → [guide/from-design-to-mvp.md](./guide/from-design-to-mvp.md) → 可跑包（例：`simples/ashare-research`）。  
配置对外协议细节 → [guide/config-overlay.md](./guide/config-overlay.md)。
