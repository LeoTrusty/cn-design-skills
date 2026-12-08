# Progressive disclosure

目标：开场上下文 **只付 standing + 触达 index**；细节按改动类型再付。

## 默认层级

1. **Standing** — 硬规矩 + 索引 + 「何时读下一层」（每条短、可链）。  
2. **Protocol** — 边界合同；例子与长表下沉或链到 pack 公开面。  
3. **按需** — 按 `changing-read`（先定 Changing/脏层）打开 protocol 子页、契约锚点；**禁止**开场灌 artifact / unmanaged / distill / 全 `protocol_roots`。  
4. **一层 references** — 编排 SKILL 直链扁文件；禁止「再进 references 子目录才找到政策」。  
5. **Artifact** — 若下游必须读：摘要首节；仍 **非** standing。

## 披露预算（与 budgets 咬合）

| 层 | 默认进 R0？ |
|----|-------------|
| standing | 是 |
| 触达 Map 行 | 是（有 beachhead 时） |
| 相关 protocol 页 | 仅当本轮改动命中 Changing→Read |
| artifact / unmanaged / distill | 否 |

## Don't

- 在 standing 内嵌整页教程「以免点开」。  
- 用「模型会自己去读」当借口把必读合同藏进 unmanaged。  
- 深树 references 或 SKILL 内联大段政策（违反 index-only）。  
- 把渐进披露做成配置布尔「enable_progressive」——**本页即政策**，不设开关。
