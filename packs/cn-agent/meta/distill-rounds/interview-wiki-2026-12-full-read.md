# Distill — interview wiki FULL READ pass

## Corpus (18 files, full text ingested)

`09-大厂Agent`, `09-rag优化`, `10-RAG`, `11-AI-Coding`, `31-RAG场景`(2702 lines),
`33-osp-sandbox`, `46-skill创建`, `47-agentmd`, `50-architecture`, `53-langfuse`,
`55-deepagents-subagent`, `56-deepagents-defaults`, `57-jev-mcp`, `61-agent-server-draft`,
`Agent学习路线`, `Google12模式`, `Harness_Engineering`, `06-ai-chat`.

Readers: parallel claim extract then maintainer triage vs pack (prior round + this).

## New ACCEPT (this pass) → landed

| Claim | Landing |
|-------|---------|
| index_gen / current alias / four-way delete | retrieval |
| FAQ short-circuit; entity hard-filter; doc_type chunkers; rewrite+original | retrieval |
| evidence conflict → surface both | retrieval |
| Plan shell + ReAct; fast/deep; summary-only sub; fake-done cap; no re-delegate on fork | orchestration |
| HITL pending TTL; enqueue+worker; API≠run concurrency; chat mutex; REST reconcile | run-lifecycle |
| Spill oversized inputs; always-loaded bounded prefs | memory |
| Progressive tool disclosure; presenter≠model-visible | tool-protocol |
| Skill progressive load; AGENTS.md as short index | prompt-channels |
| Non-blocking telemetry; error codes not string match | observability |
| Prompt vs Workflow vs Agent gate | requirements |
| allow/ask/deny modes | permissions |

## REJECT / skip (still)

- Jev MCP tool encyclopedia (API-last)
- CodeBuddy / product scripts; QuickJS iframe RPC trivia as generic default
- Framework name lists; ColBERT brand bake-offs
- `61` “how to install cn-design-skills” meta
- D2C visual-diff pipeline details → mostly frontend pack / EVAL-ONLY here

## Redundant with prior interview distill

ACL pre-filter, Parent-Child, RRF, agent multi-hop, catalog shaping, delegation freeze,
pollution→new session, harness sole executor — already landed; not duplicated.
