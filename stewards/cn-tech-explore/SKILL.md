---
name: cn-tech-explore
description: >
  Divergent tech exploration from a technical requirement: scan local article
  lists, local OSS absolute paths, and network seeds (default fetch prefers
  kimi-webbridge then direct HTTP), then write LandscapeBrief under
  .steward/explore/out and stop. Use for landscape / option maps, tech-stack
  scouting, awesome/local corpus scout. Do NOT use for single-article
  feasibility (cn-ai-dev-research), docs promote (cn-docs-protocol), writing
  production code, or Adopt final picks. Explicit for broad tech explore even
  when raw CDN times out and a browser bridge is available.
---

# Tech explore（steward）

按**技术要求发散**扫本地 + 网络证据，写完 LandscapeBrief 到 `output_root/<slug>/` **即停**。  
网络默认 **`webbridge_then_direct`**（宿主 companion `kimi-webbridge` → 直连兜底）；失败须 `UNREACHABLE`，禁止假装已读。

**不是** `cn-ai-dev-research`；**不是** `cn-docs-protocol`。本面**无**下游 handoff。

定稿：`docs/design/cn-tech-explore.md`。

## First action

1. 读本文件；按需打开 `references/`（一层）。
2. 单文可行性 / promote 写码 → **转** `cn-ai-dev-research`。
3. 受管 docs 升格 → **转** `cn-docs-protocol`。
4. 跑 resolve（**默认 ensure**）；读 `network_fetch_mode` / talk；再开扫。  
   缺 `.steward/explore.toml` → **创建**（拷 example，不覆盖已有）；**不是** Scaffold gap。见 `config-min`。

## 短环

```text
resolve（缺 toml → 创建 → 再读）
  → frame 发散轴
  → local + [network_before] + network（按 mode：webbridge → direct）
  → candidate map ≤ max_candidates
  → write out/<slug>/（channel 含 fetch_method）
  → check_explore_out → stop
```

| 步 | 读 / 跑 | 产出 |
|----|---------|------|
| 0 | `config-min.md` · `resolve_explore_config.py`（或 `init_explore_config.py`） | 全键表；缺 toml 则 `created:` |
| 1 | `diverge-axes.md` | 2–5 轴 |
| 2 | `channels.md` + 清单 + resolve 的 talk 正文 | Channel report（含 `fetch_method:`） |
| 3 | ≤ max_candidates | Candidate map |
| 4 | `output-contract.md` | 三文件 |
| 闸 | `check_explore_out.py` · `anti-patterns.md` | 红则不得 done |

```bash
python3 stewards/cn-tech-explore/scripts/resolve_explore_config.py --repo .
python3 stewards/cn-tech-explore/scripts/check_explore_out.py --repo . --slug <slug>
```

网络步：执行 resolve 的 fetch talk；加载 `webbridge_skill`（session `explore-<slug>`），daemon 地址由 companion 自发现，**不**读 explore.toml base。

## 输入

- 技术要求；可选 slug；缺 `.steward/explore.toml` 时 resolve 会创建

## 输出合同

`out/<slug>/`：`channel-report.md`（network 未 skip → **必有** `fetch_method:`）· `candidate-map.md` · `landscape-brief.md`。  
写完即停。无 Adopt 终裁。

## When NOT

| 场景 | 去哪 |
|------|------|
| 单文可行性 / promote 写码 | `cn-ai-dev-research` |
| 受管 md 升格 | `cn-docs-protocol` |
| 业务 JTBD | `cn-product-*` |
| 工具主类未定 | `cn-tool-framing` |
| 改主码 | `cn-ai-dev-*` iterate |

## 蒸馏

`meta/skill-distill` → 本目录 `references/`；过程稿只进 `docs/distill/`。
