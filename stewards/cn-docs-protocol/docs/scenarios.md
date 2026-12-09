# cn-docs-protocol · 轻开口

复制一块即可；不必先写满 tier 表。

## A. 新仓 scaffold

```text
按 cn-docs-protocol · mode=scaffold
目标仓：.
只要 P0：瘦 AGENTS、默认 .steward/docs.toml、空 MAP/STATUS。
跑 scripts/check_scaffold_p0.py；红则不得标 scaffold done。
不要生成全仓架构百科，不要把图放进 standing。
```

## B. 人手 md ingest

```text
按 cn-docs-protocol · mode=ingest
草稿：docs/notes/foo.md
判定能否升格；默认 unmanaged；要升 protocol 先给 ledger 等人确认。
```

## C. 自定义 review 目录

```text
按 cn-docs-protocol
我们二次开发 ai-dev，review 产物要放 .review/out/。
给出最小配置补丁（resolve 后路径表）+ Forbidden。
```

## D. optimize 读集

```text
按 cn-docs-protocol · mode=optimize
AGENTS 太长，docs 里很多重复。
以变少为准：ledger + 预算报告；跑 scripts/verify_doc_budgets.py；红不得标 optimize done。
不要扩写。
```

## E. AI 自建后调优

```text
按 cn-docs-protocol
仓已由 AI init 出代码与测；docs 还乱。
先确认已 scaffold；有绿测的边界再 mode=promote；漂移 align；胖了再 optimize。
不要同回合灌全仓神图进 standing。
```

## F. 架构图要不要进协议

```text
按 cn-docs-protocol · classify-only
这张 mermaid 依赖全图 / 定向读集图，能否升 protocol？
按 diagram-policy 删图判定 + tier；不要默认进 standing。
```

## G. Changing → Read 补丁

```text
按 cn-docs-protocol
改动：packages/foo 导出面 + 一篇怀疑飘了的 README。
给出 Changing→Read 补丁（change/dirty/read/skip）；不要打开全部 protocol。
```

## H. Consume vs maintain 插件/包（自定义调用面）

```text
按 cn-docs-protocol · classify-only 或给 READ 补丁
目标仓任意可安装插件/包（例：packs/<name>）：
A) consume：按公开 scenarios 开口——R0/skip？
B) maintain：改该包 docs 入口——R0/skip？
C) edit：改包内某一个 SKILL——R0/skip？
分 intent=consume|maintain|edit；禁止把该包 design/ 当仓 protocol_roots。
```

## I. 规范术语表（term-canon）

```text
按 cn-docs-protocol · mode=ingest 或 classify-only
人手想加一份「专业术语表」进 docs/protocol/glossary.md；
还想把全表贴进 AGENTS.md，并收录一批「以后可能用到」的营销同义。
按 term-canon：默认 tier、准入/拒收、standing 能否贴全表、概念表 vs 译法表；
给出 ledger；缺 glossary 文件不算 scaffold gap。
```

## J. runbook / onboarding 归类（不扩 tier）

```text
按 cn-docs-protocol · classify-only
草稿：docs/notes/oncall-runbook.md 与 docs/notes/new-hire-onboarding.md
按 tiers「常见种类」给 ledger：默认 tier、能否进 standing、要不要 promote；
不要新建 runbook tier；不要把教程塞进 AGENTS。
```

## K. decision_root + 写点 ≠ promote

```text
按 cn-docs-protocol
仓想加 docs/adr/，并把「verify 后改了 Map」当成已经 promote protocol。
给出：decision_root 最小配置（缺树≠scaffold gap）；
ledger 纠正「写点 A/B ≠ promote」；升格仍要人闸。
```

## L. Research 读集 · 禁登 Map

```text
按 cn-docs-protocol · ingest 或 classify-only
草稿：docs/notes/…（第三方参考 / 文章记忆）。
给出：默认 tier、Research 读集=unmanaged∪artifact、要不要登 MAP；
禁止为调研把 notes/design 加进 beachhead。
```

## M. research_globs（resolve 必吐）

```text
按 cn-docs-protocol · classify-only
要在 .steward/docs.toml 加 research_globs 给 research-skill。
给出：earns a setting、resolve 必吐、空数组回退 unmanaged∪artifact、
缺键≠scaffold gap；禁止不改 resolve 的死键；禁止登 Map。
```
