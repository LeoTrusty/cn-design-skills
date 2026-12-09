# Surface terms（cn-docs-protocol 规范词）

本 steward **自有**规范术语。目标仓业务词不进本页——仓级养词规矩见 `term-canon.md`。

写法纪律：一词 **仅保留此义**；易混见「不要叫」。细则仍以各 owning 页为准，本页不复述合同长文。

## 分层与归属

- **tier**：受管事实的归宿层（standing / protocol / index / generated / decision / artifact / unmanaged）。见 `tiers.md`。  
  - 不要叫：随便说的「文档类型文件夹名」。
- **home**：该事实唯一正文所在；别处只链。对齐 one home per fact。  
  - 不要叫：每一个提到它的副本都是 home。
- **standing**：每会话短命令（1–3 行 + 链）；非教程堆。可多文件（`standing_paths`），拆分见 `progressive-disclosure`。  
- **protocol**：Agent 不读会做错的边界/调用合同。  
- **decision**：难逆 why（ADR / History 索引）；路径键 `decision_root`；**不是** changelog。  
- **unmanaged**：可存在于仓内、默认不进 Agent 读集；**未升格**。  
- **目录≠升格**：落在 `protocol_roots` 内只是候选区，升格是 ledger 决策。  
- **常见种类≠新 tier**：ops/runbook、onboarding、changelog 等只做归类指引（见 `tiers`），不扩类型表。

## 模式与阶段

- **mode**：入口动词（scaffold / ingest / promote / align / optimize / classify-only）。见 `modes.md`。  
- **lifecycle 阶段闸**：何时允许变厚/变薄（scaffold → first-green promote → …）。见 `lifecycle.md`。  
  - 不要叫：把 mode 与阶段闸当成同一张表的同义词。

## 决策与动作

- **ledger**：按命题拆的决策表；动作含 `retain | rewrite | relocate | generate | reject-unmanaged | automate | promote | demote` 等。  
- **升格四条件**：行为做错 ∧ 机检不能单独表达 ∧ 跨会话仍真 ∧ 单一归属（须同时）。  
- **Scaffold gap**：空 `.steward/` / 缺 `docs.toml` 等 P0 缺口；禁静默当已 scaffold。  
- **relocate → condense → raise**：预算超限处理序；禁止静默涨顶。见 `budgets.md`。

## 读集

- **读集**：本轮实际打开的受管文档集合；成功标准是变小变准。  
- **Changing→Read**：先定改动/意图类型，再映射开哪些文档类。见 `changing-read.md`。  
- **beachhead**：Map 上少量触达行（非目录旅游）。  
- **read when**：beachhead 一行路由合同（何时打开该锚点）。  
- **consume / maintain / edit**：对可安装包——用公开面 / 改文档入口 / 改单模块正文；读集分表。  
- **pack 公开面 ≠ `protocol_roots`**：跨仓安装面与仓协议候选区分表，禁止双 home。  
- **写点 A/B ≠ promote**：ai-dev 更新触达 index / Status·ADR **不是**升格 protocol/standing；升格归本 steward。见 `lifecycle`。

## 术语两层（防混）

- **term-canon（协议）**：`term-canon.md` —— 目标仓 **怎么养** 概念术语表。  
- **surface-terms（本页）**：本 steward 规范词。  
- **目标仓 glossary / terminology 文件**：词条正文 / 译法表，路径见 `config-min`；**不是**本 references 的同名文件。  
  - 不要叫：把 `references/term-canon.md` 当成业务词条库。

## 披露

- **五层交付**：机械硬闸 → 瘦 standing → 路由索引 → 命中正文 → 外链附录。见 `progressive-disclosure.md`。  
- **R0**：开场最低读集（通常 standing + 触达 Map 行）；非「全 protocol」。  
- **Research 读集**：调研/背景对照用的可选打开集；路径键 `research_globs`（resolve 必吐；空则回退 unmanaged∪artifact）；**不是** Map / 实现默认 R0。见 `changing-read` · `config-min`。
