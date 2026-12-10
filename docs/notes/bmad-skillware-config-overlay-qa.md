# BMAD vs skillware / docs-protocol · 可配置能力（会话问答）

> **tier:** unmanaged（笔记 / 会话澄清；**非** standing / protocol；默认不进做事 R0）  
> **kind:** Q&A 记忆  
> **用途:** 对照 BMAD「配置里写 prompt」与本仓 `cn-skillware` / `cn-docs-protocol` 的配置面；从**原语**推到产品应用点。  
> **不是:** claim 真源；定稿合同以 pack / steward 正文为准。  
> **记录日:** 2026-12-10  
> **对照仓:** `/Volumes/WD_BLACK/ai_workflow/BMAD-METHOD`

## 仓内真源（链，不双写）

| 意图 | 去哪 |
|------|------|
| 配置三分合同 | [`packs/cn-skillware/skills/cn-sw-config-overlay/SKILL.md`](../../packs/cn-skillware/skills/cn-sw-config-overlay/SKILL.md) |
| 配置对外指南 | [`packs/cn-skillware/docs/guide/config-overlay.md`](../../packs/cn-skillware/docs/guide/config-overlay.md) |
| 落地样例（可自定义文件） | [`simples/ashare-research/docs/usage.md`](../../simples/ashare-research/docs/usage.md) §6 |
| docs 最小路径配置 | [`stewards/cn-docs-protocol/references/config-min.md`](../../stewards/cn-docs-protocol/references/config-min.md) |
| BMAD customize 出厂例 | `BMAD-METHOD/skills/**/customize.toml`；团队覆盖 `_bmad/custom/<skill>.toml` |
| 仓级能力摘要（artifact） | [`docs/design/cn-skillware-config-capabilities.md`](../design/cn-skillware-config-capabilities.md) |

---

## Q1：skillware 的自定义项，和 BMAD 一样在配置里写 prompt 吗？docs-protocol 呢？

**A：分层模型像；默认装载物不同。**

| | BMAD | cn-skillware（设计 + ashare） | cn-docs-protocol |
|---|------|------------------------------|------------------|
| 形态 | `customize.toml` + `_bmad/custom/*.toml` | 三分：出厂 / 安装态 / overlay | `.steward/docs.toml` |
| 配什么 | **会写 prompt 文字**（人设、菜单、钩子、透镜配方…） | **策略 TOML + 产物模板 / rubric 文件** | **只配路径与闸** |
| 合并 | shipped ← team ← user | 同思想 | defaults ← project ← user |

- skillware 的 `cn-sw-config-overlay` 明确对标 BMAD 式 `customize.toml` + resolve + 升级幸存。  
- ashare 样例实际暴露的是 `sources.toml` / `policy.toml` / `custom/templates/*` / `rubrics/*`——**不是** agent 菜单 prompt。  
- guide 仍有 TODO：通用 `customize.toml` vs 域内 `sources.toml` 命名。  
- docs-protocol：`config-min` 只管 standing / protocol_roots / budget 等；**不配置 prompt 正文**。

---

## Q2：BMAD「配置里写 prompt」长什么样？

**A：三类最常见。**

### 1）Agent 人设 + 菜单

出厂：`skills/method/bmad-agent-dev/customize.toml`  
团队覆盖：`_bmad/custom/bmad-agent-dev.toml`

- `role` / `communication_style` / `principles`：人设与原则文案  
- `[[agent.menu]]`：每项要么 `skill = "..."`，要么 `prompt = "读某 md 并照做"`  

### 2）Workflow 整段执行配方

出厂：`skills/method/bmad-build/customize.toml`

- `route_selection`：oneshot vs full 的判定话术  
- `implementation_handoff`：启动子代理的完整 prompt  
- `[[workflow.*_lenses]].instruction`：审阅透镜整段配方  
- Dev agent 上还有空槽：`build_before` / `build_after` 等  

### 3）会话事实 / 完成后指令

- `persistent_facts`、`on_complete`、`external_handoffs`、`visuals` 等  

机制：出厂 toml **勿手改**（更新覆盖）→ 改 `_bmad/custom/`；resolve / render 后插入 skill 正文或当子代理启动词。

---

## Q3：还有像 `persistent_facts` 这种「又能写字、又能挂文件」的键吗？

**A：有一整族。规则是前缀分流。**

| 前缀 | 含义 |
|------|------|
| （无） | 字面事实 / 指令（prompt） |
| `file:` | 路径或 glob；读入内容当值 |
| `skill:` | 调已安装 skill（可带参数） |
| `tool:` | 点名 MCP/工具 + 何时用 |

**同族键（节选）：**

| 键 | 典型 skill | 形态 |
|----|------------|------|
| `persistent_facts` | 几乎所有 agent/workflow | 句子 **或** `file:` |
| `review_guidance` | bmad-review | 指令 **或** `file:` |
| `style_guide` | bmad-review（标量） | 指南名 **或** `file:` **或** 内联规则 |
| `html_theme` | bmad-deep-recon | 空/内联 **或** `file:` |
| `doc_standards` | facilitate / deep-recon | `skill:` / `file:` / 纯文本 |
| `[[research_types]].pack` | deep-recon | 相对 md **或** `file:{project-root}/...` |
| `creative_tools` | ux-designer | `file:` / `skill:` / `tool:` / 纯文本 |
| `external_sources` | project-context 等 | 同上四选一 |

`activation_steps_*`、`on_complete` 等偏**纯指令**；`brain_methods`、多数 `output_*` 偏**纯路径**——不要和双模族混为一谈。

---

## Q4：还有其他「产品形态」场景吗？怎么从原语看？

**A：产品很多，根上原语很少。先原语，再应用点。**

### 原语（最基本的动态可配置能力）

| # | 原语 | 一句话 |
|---|------|--------|
| 1 | 键值覆盖 | 出厂 ← 团队 ← 个人；标量替换 |
| 2 | 列表合并 | 数组追加，或按 `code`/`id` 同行替换 |
| 3 | 双模值 | 字面 **或** `file:`（可再扩 `skill:` / `tool:`） |
| 4 | 路径锚点 | `{project-root}` / `{skill-root}` / `{output_folder}` |
| 5 | 单一 resolve | Agent 不手并；只读 resolve（防 dead key） |
| 6 | 升级幸存 | overlay 在 update 冲不掉的目录 |
| 7 | 禁止项 | 硬闸 / checker 不可用配置关掉 |

拼成四种基本能力：

```text
A. 注入上下文     = 双模值 + 列表合并
B. 改执行话术     = 键值覆盖（长/短字符串）
C. 改资源指针     = 路径锚点 + 覆盖（模板/策略/产物根）
D. 改可选动作表   = 按 id 合并（菜单/透镜/技法行）
```

递进：

```text
能覆盖一个值
  → 能合并一张表
    → 值可以是「话」或「文件」
      → 能换上下文 / 模板 / 某步话术
        → 产品才长出菜单、透镜、派对、模板库…
```

### 产品应用点（原语 → 用户痛）

| 应用点 | 主要原语 | 例子 |
|--------|----------|------|
| 团队规矩不 fork | A + 6 | `persistent_facts`；ashare `sources.toml` |
| 长规范不塞 toml | A 的 `file:` | standards.md、style_guide、rubric |
| 改某步怎么干 | B | `on_complete`、handoff、透镜 instruction |
| 模板换皮 | C | facilitate 模板库；ashare `custom/templates/` |
| 策略与软偏好 | 1 + 7 | `policy.toml`；`route`/`review` 档；禁关硬闸 |
| 加入口不新装包 | D | `[[agent.menu]]`、research_types、party 成员 |
| 落盘随项目变 | C | `output_folder`；docs-protocol `review_root` |
| 本轮临时拧一把 | 1（调用 overlay） | `--set workflow.review=quick` |
| 人设语气微调 | B（边界） | 可改 style/principles；**不可**改 name/title |

### 本仓落点

| 面 | 走到哪 |
|----|--------|
| skillware 真源 | **已蒸馏**进 `cn-sw-config-overlay`：WHAT A–D + WHEN 缝 + 双模；见 [validate-r2](../../packs/cn-skillware/docs/distill/validate-r2-config-capabilities.md) |
| ashare 样例 | 仍主要 **A（策略）+ C（模板/rubric）+ 三分 + 禁止项**；未默认上 D / 人设 prompt-in-toml / 缝 |
| docs-protocol | 几乎只有机制原语 + **C（路径）**；不做 prompt/菜单 |

产品对齐优先级（**非**正文合同）：缺双模 A 与命名缝时优先补值形态与 WHEN 轴；D 仅多动作表产品再上。

---

## 负空间

- 不把本笔记升格成 `cn-sw-config-overlay` 或 `config-min` 正文（真源以 skill / guide 为准）。  
- 不把 BMAD 菜单/派对等产品壳当作 skillware 必做清单。  
- 细节漂移时以对照仓当前 `customize.toml` 与本仓 skill 正文为准。  
- 不进 `STATUS.md`（落盘 ≠ 当前片风险）。
