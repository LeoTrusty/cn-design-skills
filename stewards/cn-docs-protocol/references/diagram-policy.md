# Diagram policy

图 **不是** 默认协议面。先定 tier，再问是否进读集。成功标准与全文一致：读集变小——不是「每仓都有一张神图」。

## 分类 → Tier

| 图类型 | Tier | 进默认读集？ | 说明 |
|--------|------|--------------|------|
| **定向 / 读集图**（Changing→Read、目录边界、旅程×表面） | 可薄 **protocol** | 仅当命中改动类型 | 有序地图 + 链到 home；受 `budgets`；禁状态贴纸（implemented!/future:） |
| **公开边界合同图**（三分层、契约真源关系、禁止覆盖面） | **protocol** 或紧邻一页 | 按 Changing→Read | 约束须抽成**可引用条目**；勿只活在 mermaid 里（图挂了 Agent 仍须能执行条文） |
| **机检生成图**（依赖图、OpenAPI 图、module-graph） | **generated** | 否（协议只链） | CI/工具再生；**禁手改**；过期靠 freshness 闸，不靠手绘同步 |
| **定稿 / 阶段 DAG**（Artifact DAG、feature 阶段图） | **artifact** | 否 | 跟 feature/定稿树；非 standing；摘要可链，正文不进 R0 |
| **讲解 / 海报 / 全仓美图** | **unmanaged** | 否 | 可存在；默认不进 Agent 读集；不得冒充 protocol |

「architecture.md 里的有序地图」≈ 定向图候选：深seek 式 *ordered map*（组成、核心包、环、缝、扩展点）可薄 protocol；**类型定义游 / 包内细节 / 决策 why** 不进此图——链到 owning 页。

## 删图判定（升格闸）

对候选升格的图问：

> **删掉这张图后，Agent 是否仍能从 standing / Map / 机检契约推出正确行为？**

| 答案 | 动作 |
|------|------|
| **能** | **不**升格为 protocol；留 unmanaged/artifact/generated 链，或删图留条文 |
| **不能** | 可薄升格为 protocol（或边界条文 + 小图）；须过升格四条件 + 预算；约束写成可引用条目 |

补充：

- 图只是「好看导航」→ 通常 **能**删 → 不升格。  
- 图是唯一记载「禁止覆盖 / 读写方向」且无条文 → **不能**只留图；先抽条文，图变附录。  
- 生成大图永远走 generated；**不**因「删了就看不到全仓」而升 standing。

## 与生命周期咬合

| 阶段 | 图策略 |
|------|--------|
| **scaffold** | **零**神图进 standing；不预画全仓依赖图当协议 |
| **first-green promote** | 仅当删图判定=不能，且有行为证据 → 薄定向/边界图 |
| **align** | generated 重跑；手改生成图 = 缺陷；定向图标注意图内「当前态」贴纸 |
| **optimize** | 大图 demote/移出读集；双写图删一留链；禁止把生成图默认塞进 standing「方便全面」 |

## 体裁规则（薄 protocol 图）

1. **一图一目的**（读序 / 边界 / 真源关系）——勿一张图兼任游记+状态+愿望。  
2. **节点可点名到路径或契约锚点**；禁止装饰性孤岛节点。  
3. **禁实现状态注释**（implemented!、future:、WIP%）——状态进 Status/机检，不进协议图。  
4. **预算**：计入所属 protocol 页行数顶；超限先拆图或改链 generated，再考虑涨顶。  
5. **双语/多栈**：不设「每宿主一张图」配置键；需要时链 pack 公开面，不复制进 steward 政策。

## 与邻域

| 邻居 | 分工 |
|------|------|
| `tiers` | 图的 tier 归属与升格四条件 |
| `lifecycle` | 何时允许第一张薄图出现 |
| `budgets` / `progressive-disclosure` | 图进哪一层读集、超限怎么拆 |
| `cn-ai-dev` | 可消费「链到 generated/定向图」的读点；**不**拥有升格政策 |
| 域 `cn-*-design` | 定稿里的 DAG/架构图 → **artifact**，非本 steward standing |

## Don't

- scaffold/optimize 把生成大图默认塞进 standing 或 R0。  
- 只靠 mermaid 承载 Forbidden / 契约，无条文可引用。  
- 手改 generated 图「先应付 review」。  
- 全仓海报冒充 protocol。  
- 为每张图新增布尔配置键（`enable_architecture_diagram`）——政策在本页，不在开关。
