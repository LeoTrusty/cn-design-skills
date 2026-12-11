# cn-tech-explore — Skillware 系统设计定稿

status: draft  
skills: cn-skillware-design + cn-sw-*  
scope: architecture only — 实现落 `stewards/cn-tech-explore/`；本文件非 SKILL 正文  
prior: 会话 plan「cn-tech-explore steward」；实测 `raw.githubusercontent.com` Connection timeout，而 `api.github.com` / jsDelivr / 本机 kimi-webbridge 路径可用  

## Decision delta（相对首版 draft）· `cn-skillware-design`

| Decision | Prior | New | Trigger evidence | Action |
|----------|-------|-----|------------------|--------|
| 网络取数策略 | 隐含「直连 seed URL」 | **默认可配**：`webbridge_then_direct`；话术可 overlay | raw CDN 超时；用户要求 kimi-webbridge；笔记 WHAT A/B/C | **change** |
| Config WHAT | 仅 **C** | **A + B + C**（D defer）；缝 `network_before` 可选 | 团队要配「怎么取网」且不 fork SKILL | **change** |
| Runtime 依赖 | 仅 explore skill + scripts | + **宿主 companion skill** `kimi-webbridge`（非 host agents/） | webbridge 是浏览器扩展/daemon，非本树脚本 | **change** |
| Channel 诚实 | UNREACHABLE 笼统 | 须记 **fetch_method** + webbridge 失败不得标 OK | 假完成：daemon 挂仍写 network OK | **change** |
| 其余 Pass-1 锁（终点 out/、无 docs/research 流水线、skills+scripts、无 hooks…） | — | — | Change it when 未命中 | **keep** |

---

## 1. Clarify — 产品形状与失败代价 · `cn-sw-requirements-scoping`

| Field | Choice |
|-------|--------|
| Primary class | **single**（一件事一个入口；非 pipeline / 非日一平台） |
| Delivery shape | **steward**（`stewards/cn-tech-explore/`；家族横切面，**非**可安装域 pack） |
| Failure that must be script-deniable | (1) explore done 但缺三产物/节形 (2) Channel report 缺诚实声明槽 (3) **声称 network OK 但未写 fetch_method，或 webbridge/直连均失败仍写 OK** |
| MVP 2–4 | (1) 发散轴 + 默认双通道 (2) `.steward/explore.toml` + md 清单 (3) LandscapeBrief → `out/<slug>/` 即停 (4) resolve + checker；(网络) **可配取数：默认 webbridge→直连，话术 A/B 可 overlay** |
| Named OOS | **不**串 `cn-docs-protocol` / `cn-ai-dev-research`；**不**写主码 / Adopt；**不** host `agents/`；**不**日一 marketplace；**不** skill-creator 主路径；**不**把清单并进 `docs.toml`；**不**用 overlay 关 checker / 伪造 network OK；**不**把 kimi-webbridge 打进本 steward 二进制（只声明依赖与话术） |
| Start rung | 1（single + scripts）；网络取数是 **同一 skill 内策略**，不另开产品 |

一句话范围：按技术要求做**多源发散**调研；网络通道按 resolve 策略取页（默认 **kimi-webbridge 优先**）；写完 LandscapeBrief 到 `.steward/explore/out` **即结束**。

### 假设

| # | Assumption |
|---|------------|
| A1 | 目标仓可写 `.steward/`；零配置用 shipped defaults 可跑 |
| A2 | 本地**仓库**以绝对路径给出；清单可为多 md（toml 数组或入口 include） |
| A3 | 网络：默认先试 **kimi-webbridge**（用户浏览器会话）；失败再 **direct**（curl/宿主 HTTP）；皆失败 → `UNREACHABLE`，不假装 |
| A4 | kimi-webbridge **自发现** daemon（explore **不**配 base URL）；未装扩展/daemon = 按 mode 降级或 `UNREACHABLE` |
| A5 | 升格 docs / 开 research **不在本产品合同内** |

### Journey install→run→upgrade

| Step | empty | error | deny |
|------|-------|-------|------|
| install | 无 explore.toml → resolve **ensure 创建**（拷 example，不覆盖）；非 Scaffold gap | 目录名错；example 资产缺失 | 无 SKILL 自称已装；**禁止**缺 toml 学 docs 先拦；**禁止**不创建却称 overlay 已落盘 |
| run local | 清单空 → `EMPTY_SOURCE` | **仓库**相对路径 → 配置红；相对 `*.md` = include | — |
| run network | mode 允许时 webbridge 未就绪 → 试 direct 或 `UNREACHABLE` | seed 全失败 | **禁止**无 fetch_method 的 OK；checker 否决缺槽 |
| upgrade | — | — | 不得删 `out/`；overlay 话术/清单须保留 |

## 2. Quantify — 预算 · `cn-skillware-design`

| Metric | Initial | Note |
|--------|---------|------|
| Surfaces in v1 | 2 + companion | skills+scripts；**依赖**宿主 `kimi-webbridge` skill（非本树 surface） |
| Script-gate coverage | 结构项 100% | 含 channel 状态词 + **fetch_method** 行（network 未 skip 时） |
| Artifact files / run | 3 | 不变；取数细节写进 `channel-report.md` |
| Config layers | 3 | shipped / project+lists+talk / out |
| WHAT exposed | A,B,C | D defer |
| Named seams | 1 | `network_before`（默认空 = no-op） |
| max_candidates | 12 | — |
| SKILL.md budget | ≤500 行 | 取数细节进 `references/channels.md` + `assets/network-fetch-talk.default.md` |
| Hosts v1 | 1 | Cursor；webbridge 需本机 daemon+扩展 |

## 3. Pass-1 决策锁 · `cn-skillware-design`

1. **single + steward**；终点 = `output_root/<slug>/`  
2. **无** docs-protocol / ai-dev-research 流水线  
3. **配置 ≠ 产物**  
4. 双通道默认；`skip_channels` 显式跳过  
5. **skills + scripts**；无 commands / hooks / agents/  
6. 单次短环  
7. 结构 checker；无独立 landscape verifier  
8. skill-creator 不进主路径  
9. **网络取数默认可配 `webbridge_then_direct`**；话术 B 可 `file:`；companion = kimi-webbridge  
10. **Forbidden：overlay 不得取消诚实声明 / 关 checker**

## 4. Runtime surface · `cn-sw-runtime-surface`

| Surface | v1 | Why / why not |
|---------|----|---------------|
| skills | **yes** | `cn-tech-explore` |
| scripts | **yes** | resolve + check_explore_out |
| commands / hooks / bin / agents/ | **no** | 同首版 |
| companion（宿主） | **kimi-webbridge** | 浏览器真会话读 seed；**不是** host `agents/` 目录 |

Host Stop hook 仍不引入；与 config **lifecycle seam** 切刀保持。

## 5. Determinism / 完成条件否决 · `cn-sw-determinism-boundary`

| Done claim | Observable | Veto | Notes |
|------------|------------|------|-------|
| explore complete | 三文件非空 + 节形 | `check_explore_out` | 同首版 |
| channels honest | local+network 槽 + 保留字 | 同脚本 | — |
| network method honest | network 未 SKIPPED 时，channel-report 含 `fetch_method:` 行（`webbridge` \| `direct` \| `mixed` \| `none`） | 同脚本 | **新增** |
| webbridge 伪成功 | — | 合同：失败须 `UNREACHABLE`/`CONFIG_ERROR`，禁 OK | LLM；脚本查关键词槽 |
| candidates capped | 行数 ≤ max_candidates | 同脚本 | — |
| handoff | — | N/A | — |

### Checker ladder

1–3 同首版（exists / placeholders / brief 节形）。  
4. network 未 skip → 必须匹配 `(?i)fetch_method\s*:`  
5. Stop — landscape 质量 / Adopt → 不进 checker  

## 6. Orchestration / 阶段 · `cn-sw-orchestration`

仍非多阶段 DAG。短环：

```text
resolve
  → frame 发散轴
  → local 扫
  → [seam network_before]
  → network：按 network_fetch_mode 取 seed
       webbridge_then_direct（默认）: webbridge → 失败则 direct
       webbridge_only | direct_only
  → map ≤ max_candidates
  → write out/<slug>/ → check_explore_out → stop
```

- webbridge 会话名建议：`explore-<slug>`；`group_title` 用人话（如「explore 网络种子」）  
- 同 slug 重跑覆盖；brief 注明 rerun  

## 7. Routing / catalog · `cn-sw-routing-catalog`

同首版；description 可补「网络默认浏览器桥 / 超时诚实声明」。  
**不**把 kimi-webbridge 做成第二路由入口抢触发——由 explore 在通道步 **显式加载** companion。

## 8. Artifact truth · `cn-sw-artifact-truth`

根与三文件表 **keep**。  

`channel-report.md` **增补必填**（network 未 skip）：

```markdown
## network
fetch_method: webbridge   # 或 direct | mixed | none
status: OK | UNREACHABLE | ...
# 可选：tried webbridge → error; fell back to direct
```

浏览器摘录**不要**另开第四必检文件（控预算）；需要长摘录时写入同目录可选 `network-notes.md`（**不**进 checker 必需集）。  
Upgrade 仍不得删 `out/`。

## 9. Config overlay / 三分 · `cn-sw-config-overlay`

| Layer | Path | Upgrade |
|-------|------|---------|
| **0 Shipped** | steward 树 + `network-seeds.default.md` + `network-fetch-talk.default.md` | 随更新覆盖 |
| **1 Project resolve** | `.steward/explore.toml` | 保留 |
| **2 Overlay 内容** | 三份清单 md + 可选 `network-fetch-talk.md` / policy 句 | **必须保留** |
| **3 Artifacts** | `.steward/explore/out/` | **永不 wipe** |

### WHAT / WHEN

| Axis | v1 |
|------|-----|
| WHAT | **A** 网络政策事实；**B** 取数话术；**C** 路径/URL/枚举；**D defer** |
| WHEN | Global 键 + 缝 **`network_before`**（默认空） |
| 切刀 | seam ≠ host Stop hook |

### 键合同（含新增）

| 键 | 默认 | Shape | WHAT |
|----|------|-------|------|
| `local_articles_md` | `.steward/explore/local-articles.md` | path | C |
| `local_repos_md` | `.steward/explore/local-repos.md` | path \| path[]（resolve → list） | C |
| `network_seeds_md` | `.steward/explore/network-seeds.md` | path | C |
| `output_root` | `.steward/explore/out` | path | C |
| `skip_channels` | `[]` | array | C |
| `max_candidates` | `12` | int | C |
| `config_path` | `.steward/explore.toml` | path | C |
| `network_fetch_mode` | `webbridge_then_direct` | enum：`webbridge_then_direct` \| `webbridge_only` \| `direct_only` | C |
| `webbridge_skill` | `kimi-webbridge` | string（极少改；默认即可） | C |
| `network_fetch_talk` | （空 → shipped talk） | dual-mode 字面 \| `file:` | B |
| `network_policy_facts` | `[]` | dual-mode list | A |

- **不暴露 `webbridge_base`**：daemon 地址归 companion 自发现，不 earns explore 配置键。  
- 项目 toml **默认可不写网络键**；需要时通常只覆写 `network_fetch_mode`。  
- 不加布尔「启用 webbridge」；用 **enum mode**。  
- Forbidden：关 checker；缝/话术伪 OK；清单进 `docs.toml`。

### Shipped `network-fetch-talk.default.md`（B 合同摘要）

1. 读 resolve 的 mode / skill 名（无 base URL 键）。  
2. webbridge：加载 companion（自发现 daemon）；`session=explore-<slug>`；navigate/read；失败 → 记错误，**不**标 OK。  
3. `direct`：宿主 HTTP/curl；超时同前。  
4. `webbridge_then_direct`：先 2 后 3。  
5. 写 `fetch_method` + 保留字状态。

### MD 清单形

repos：绝对路径仓库行；相对 `*.md` = include 另一份清单。`local_repos_md` 可为 path 或 path[]。  
种子可为 raw、jsDelivr 或任意 https；**取数方式由 mode 决定**，不靠改 URL 才能活。

## 10. Progressive load · `cn-sw-progressive-load`

| Layer | Content |
|-------|---------|
| Always | name + description |
| On select | SKILL 短环；指针到 config / channels |
| On need | `config-min` · `channels`（含 fetch 阶梯）· `diverge-axes` · `output-contract` · `anti-patterns`；话术默认 md |

## 11. Authority / review · `cn-sw-authority-review`

同首版（无独立 verifier）。webbridge 只是取证通道，不授予 Adopt 权。

## 12. Verification tiers · `cn-sw-verification-stack`

| Tier | v1 | Gate |
|------|----|------|
| 1 | 结构 + 新键出现在 resolve 输出 + example talk 资产存在 | PR |
| 2 | 正例含 webbridge/网络发散；负例：单文可行性、docs 升格 | 轻 |
| 3 | 延后；可选加「伪 OK」陷阱用例 | — |

Traps 增：webbridge 未连仍标 network OK；`network_fetch_talk` declare 但 SKILL 不读（dead key）。

## 13. Packaging / release · `cn-sw-packaging-release`

同首版。说明：消费方需自备 kimi-webbridge（安装链出帮助页，不打进 steward 包）。

## 14. Host adapter · `cn-sw-host-adapter`

| Surface | Logical | Cursor v1 | Gap / degrade |
|---------|---------|-----------|---------------|
| explore skill | steward | 仓内路径 | — |
| scripts | resolve/check | python3 | — |
| network webbridge | companion skill（自发现 daemon） | 用户扩展+daemon | 未就绪 → mode 降级或 UNREACHABLE |
| network direct | curl/HTTP | 依赖出口 | raw CDN 可能仍超时；可配镜像 seed |

## 15. Scaling · `cn-sw-scaling-evolution`

| Current | 1 + 网络策略键 |
| Climb | 多阶段深读；或「浏览器取证」抽成独立 companion 产品被多 skill 复用 |
| Signal | 多个 steward 复制同一 webbridge 话术 → 抽共享 A/B 模块 |

## 16. Diagram · `cn-sw-architecture-diagram`

```mermaid
flowchart TB
  subgraph shipped [Layer0_Shipped]
    skill[cn-tech-explore]
    seedsDef[network-seeds.default]
    talkDef[network-fetch-talk.default]
  end
  subgraph project [Layer1_2_Project]
    toml[explore.toml]
    lists[seed_and_repo_md]
    talkOv[network_fetch_talk_overlay]
  end
  subgraph host [HostCompanion]
    wb[kimi-webbridge]
    daemon[daemon_10086]
  end
  subgraph artifacts [Layer3_Artifacts]
    outSlug["out/slug/"]
    ch[channel-report]
    cm[candidate-map]
    lb[landscape-brief]
  end
  req[TechRequirement] --> skill
  skill --> resolve[resolve_explore_config]
  toml --> resolve
  lists --> resolve
  seedsDef --> resolve
  talkDef --> resolve
  talkOv --> resolve
  resolve --> localScan[local_channel]
  resolve --> netMode[network_fetch_mode]
  netMode -->|webbridge| wb
  wb --> daemon
  netMode -->|direct_fallback| direct[HTTP_curl]
  localScan --> outSlug
  wb --> outSlug
  direct --> outSlug
  outSlug --> ch
  outSlug --> cm
  outSlug --> lb
  lb --> checker[check_explore_out]
  checker --> stopNode[stop]
```

## 17. Decision 表 · `cn-skillware-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| single + steward 非 pack | 横切；免装包税 | 发现性弱 | 要独立 skills add 产品 |
| 终点 out/ 即停 | 边界清 | 人另开升格/深证 | 强制自动 promote 出事 |
| toml + md 三分 | 可配不抹产物 | 多配置面 | 只想 docs.toml 一处 |
| skills+scripts 无 hooks | 可移植 | 口头 done | 连续假完成 → Stop hook |
| 双通道 + skip_channels | 默认双开 | 空 local 噪声 | 多数仓永无 local |
| max_candidates=12 | 防 sweep | 截断长尾 | 复盘常丢候选 |
| **network_fetch_mode 默认 webbridge_then_direct** | 绕 raw CDN；保直连兜底 | 依赖本机扩展 | 无桌面/无扩展环境为主 → 改默认 direct_only |
| **A+B talk dual-mode + C 指针** | 团队可改话术不 fork | 键面变大 | 零团队共享 → 可缩回写死 channels |
| companion kimi-webbridge 非 agents/ | 真浏览器会话 | 宿主矩阵变复杂 | 官方稳定 raw 或全镜像种子且无登录页需求 |
| fetch_method 进 checker | 否决伪 OK | 报告多一行 | 误杀过高 → 放宽为 warn（须 ADR） |
| Tier3 延后 | 范围控 | 行为靠人 | 走 skill-evals |

## 18. Stress · `cn-skillware-design`

| Failure | Mitigate | Recovery |
|---------|----------|----------|
| 缺三文件称 done | checker | 补写 |
| local 空装已读 | EMPTY_SOURCE | 补清单 |
| raw 超时 | webbridge 优先；或种子改镜像 URL | 换 mode/种子 |
| daemon/extension 未连 | mode 降级或 UNREACHABLE；禁 OK | start daemon / 装扩展 |
| webbridge 通但标错 fetch_method | checker 要 fetch_method 行 | 改报告 |
| awesome 整树当读 | channels + max_candidates | 轴下钻 |
| update 删 out/ | packaging 禁 | git 恢复 |
| overlay 指示「失败写 OK」 | Forbidden + anti-pattern | 拒收配置 |
| talk 键 dead | resolve 吐出 + SKILL 必读 | Tier1/评审 |
| 与 research 抢触发 | description | 改文案 |

## 19. Pivot · `cn-skillware-design`

| 若信号… | 只重画… |
|---------|----------|
| 多阶段深读流水线 | Orchestration + Artifact DAG |
| 连续忽略 checker | hooks + Host matrix |
| 多 skill 复用 webbridge 话术 | 抽出共享 companion 模块；本面只留 C 指针 |
| 无 GUI CI 为主战场 | 默认 `direct_only` + 镜像种子 |
| 强制自动升格 docs | 新边界（OOS） |

## 20. Weakest point · `cn-skillware-design`

**网络默认绑本机 webbridge**：在无扩展/无桌面环境会常走降级或 UNREACHABLE——与「raw 超时要能调研」并立。次弱：无 hooks 时口头 done；再次：awesome 匹配仍靠 LLM。

## 21. Skills composed

`cn-skillware-design` · `cn-sw-requirements-scoping` · `cn-sw-runtime-surface` · `cn-sw-determinism-boundary` · `cn-sw-orchestration` · `cn-sw-routing-catalog` · `cn-sw-artifact-truth` · `cn-sw-config-overlay` · `cn-sw-progressive-load` · `cn-sw-authority-review` · `cn-sw-verification-stack` · `cn-sw-packaging-release` · `cn-sw-host-adapter` · `cn-sw-scaling-evolution` · `cn-sw-architecture-diagram`  
（实现时消费宿主 skill **`kimi-webbridge`**，非本仓积木。）

## 22. 实现落点（下游；本定稿不执行）

```text
stewards/cn-tech-explore/
  SKILL.md                          # 短环写入 network 阶梯；先 resolve
  references/config-min.md          # 新键 + Forbidden + First-run：缺 toml → 创建
  references/channels.md            # fetch_method + webbridge/direct
  references/output-contract.md     # channel-report 增补
  references/anti-patterns.md       # 伪 OK / dead talk key / 缺 toml≠scaffold；须 ensure
  assets/network-fetch-talk.default.md
  assets/explore.toml.example       # ensure 源；拷到 .steward/explore.toml
  scripts/resolve_explore_config.py # 默认 ensure + 吐出新键
  scripts/init_explore_config.py    # 显式 ensure
  scripts/check_explore_out.py      # fetch_method 槽
```

项目侧示例：

```toml
# .steward/explore.toml — network keys optional; shipped defaults suffice
# network_fetch_mode = "direct_only"
```

**不**改 `cn-ai-dev-research` / `cn-docs-protocol` 流水线挂钩。
