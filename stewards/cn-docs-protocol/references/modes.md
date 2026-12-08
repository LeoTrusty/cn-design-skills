# Modes

| Mode | 何时 | 默认写入 |
|------|------|----------|
| **scaffold** | 新仓 / AI 自建后首次 | 仅 P0：standing 瘦条 + 空 Map/Status 骨架 + 默认 config；**不**灌百科 |
| **ingest** | 人手加了 md | 见下节；默认 unmanaged |
| **promote** | 行为已证明边界 | unmanaged/提案 → protocol/standing（人闸） |
| **align** | 怀疑文档↔代码漂移 | 以代码/机检为准；只改触达；禁止散文盖代码 |
| **optimize** | 读集胖 / 超预算 / 双写 | relocate/condense/demote；成功 = 变少变准 |
| **classify-only** | 只要判定 | 只出 ledger + tier，不落盘 |

Bootstrap 一次写满 protocol = **反模式**（`anti-patterns` · `lifecycle`）。  
**阶段闸**见 `lifecycle`：scaffold 不得借 **ingest** 灌满 protocol；promote 默认落在 first-green 之后。

## ingest 程序（默认）

1. **定位**：草稿路径；是否落在 `protocol_roots` / `standing_paths` / 其它。  
2. **默认 tier = unmanaged**（即使放在 protocol 目录下——目录≠升格）。  
3. **对每条材料命题**跑 `tiers` 升格四条件；拆成 ledger 行（勿整文件一锅）。  
4. **查重**：与已有 standing/protocol 是否双 home → 倾向 `relocate`/`reject` 复述。  
5. **机检可替？** → `automate` 优先；散文暂 retain 直到检查上线。  
6. **产出**：ledger + 建议 tier；`promote_requires_human=true` 时 **停在提案**，不静默写入 standing/protocol。  
7. **落盘（若授权）**：只写批准的 home；原稿可留 unmanaged 或改链到 home。

**目录落在 protocol_roots 内 ≠ 已升格。** 升格是 ledger 决策，不是路径副作用。
