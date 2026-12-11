# 规范术语（cn-design-skills）

本仓 **概念 term-canon**。一词一义；细则链 owning 页，本页不复述合同。  
养词规矩 → `cn-docs-protocol` · `references/term-canon.md`。  
docs 治理面自有词 → `stewards/cn-docs-protocol/references/surface-terms.md`（不在此复写）。  
给人扫读的摘要 → [`docs/intro/zh/concepts.md`](../intro/zh/concepts.md)（unmanaged；**定义仍以本页为准**）。

成功：命名冲突↓——不是词条覆盖率↑。

## 布局面

- <a id="pack"></a>**pack**：`packs/cn-*` 可安装域插件。  
  - 仅保留此义：对外可装的域积木集合。  
  - 不要叫：steward、meta 维护协议、「随便一个 cn- 目录」。
- <a id="steward"></a>**steward**：`stewards/cn-*` 家族治理面（可蒸馏、**非** pack）。  
  - 仅保留此义：仓级 framing / docs 政策 / tech-explore 等横切面。  
  - 不要叫：域 pack、`cn-*-design` 定稿编排器、业务 JTBD 面。
- <a id="meta"></a>**meta**：`meta/` 家族契约与维护机器（distill / evals / design-doc-review / OWNERSHIP / NAMING）。  
  - 不要叫：域定稿正文、pack 公开 GUIDE。
- <a id="block"></a>**积木**：pack 内可引用的块 skill（目录名 = `name` = 全局 ID）。  
  - 不要叫：整个 pack、steward、玩具 `skill-creator` 脚手架。
- <a id="shell"></a>**壳**：skill **产品壳**（Surface / overlay / Host 等）——归 `cn-skillware` / `cn-sw-*`。  
  - 不要叫：受管 md 协议、业务 JTBD、ai-dev 实现环。

## 维护机器（勿糊）

- <a id="distill"></a>**蒸馏（distill）**：原料 → claim triage → ACCEPT 落到目标面 `references/`（或 SKILL 编排闸）；过程稿只进该面 `docs/distill/`。协议 → `cn-skill-distill`。  
  - 不要叫：直接改 intro 当落地、把过程稿升格为 references。
- <a id="skill-distill-vs-skillware"></a>**`cn-skill-distill` / `cn-skill-evals`**：meta 维护协议（加深正文 / 落地后打分）。  
  - 不要叫：`cn-skillware` / `cn-sw-*`（生产级 skill 产品工程）。
- <a id="one-home"></a>**一事实一归属**：新 claim 先查 `meta/OWNERSHIP.md` + 目标 `OWNERSHIP.*`；跨面 **链接**，不复制长文。  
  - 不要叫：多处各写一套「差不多」定义。

## 文档面（仓级）

- <a id="standing"></a>**standing**：本仓即 `AGENTS.md`——每会话短命令；非教程堆。  
- <a id="protocol-roots"></a>**protocol 候选区**：`docs/protocol/`（`protocol_roots`）——**目录≠升格**；升格走 ledger + 人闸。  
- <a id="intro"></a>**intro**：`docs/intro/**` ——给人看的仓级介绍；配置为 **unmanaged**，默认不进 Agent 协议读集；**不是** claim 归属真源。  
  - 不要叫：把 intro 当 OWNERSHIP / pack GUIDE 的替代真源。
- <a id="pack-public"></a>**pack 公开面**：各 pack 的 GUIDE / scenarios / architecture——与仓 `protocol_roots` **分表**。  
  - 不要叫：把 pack `docs/design/` 或 intro modules 复述当成仓 protocol。

## 产品 / 工具切刀

- <a id="jtbd"></a>**JTBD / 业务产品 framing**：归 `cn-product-*`。  
  - 不要叫：塞进 steward、或用 tool-framing 替代。
- <a id="tool-framing"></a>**工具主类（CLI / MCP / companion skill / DevTool）**：归 `cn-tool-framing`。  
  - **禁止**蒸进 `cn-product-*`。
- <a id="product-steward"></a>**Product steward**：**未建**。勿假装已有目录、勿发明平行归属面。
- <a id="tech-explore"></a>**`cn-tech-explore`**：技术要求 → 多源发散 landscape → `.steward/explore/out` 即停。  
  - 不要叫：`cn-ai-dev-research`（可证伪可行性 / promote）、`cn-docs-protocol` 流水线、写码轨。
