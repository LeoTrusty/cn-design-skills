# Distill — DeepSeek Harness / DSH (+ Pi loop, transferable)

## Corpus

`各行业Harness/`：DSH 架构/Cordis/装配/Session/多Agent/记忆/RSI/Tool→CodeMode；
源码实战 ch1–4；`一行行拆解 agent-loop`；Pi session tree / loop lifecycle / 持久化；
`面试题/59-dsh-codereview.md`.

## Validate (ACCEPT landed)

| Claim | Landing | Strength |
|-------|---------|----------|
| Append-only session log; fork/replay derived | run-lifecycle | default |
| model-visible ⇔ logged | run-lifecycle + prompt-channels | **default** |
| Turn/Step/Run layered done signals; terminate ≠ end session | run-lifecycle | default |
| Content vs schedule; steering after tool batch | run-lifecycle + orchestration | default |
| Human plane ⊥ loop; deny→logged tool result | run-lifecycle + permissions | default |
| Write–manage–read; recall≠inject; branch-local compaction | memory | default |
| Code-mode/PTC; barrier vs rolling pool; pre/exec/post | tool-protocol | heuristic / default under load |
| Subagent as seam; one-shot vs continuable; scripted workflow limits | orchestration | default |
| Execute-point deny | permissions | **default** |
| Harness self-edit ≠ RSI; bounded edit surface | scaling-evolution | default |
| Lineage metadata not model-visible | observability | heuristic |
| Profile/bundle/patch replace-by-id | providers/dsh.md | platform |

## REJECT

- Cordis/npx/API encyclopedias as generic defaults
- Community plugin names as required architecture
- “Unknown event must fail rebuild” as universal (keep deep-dive only if product needs strict schema) — **soft REJECT for SKILL**, optional in dsh provider culture
- ReactNode client subscription trivia from 59-codereview (product UI)

## New files

- `cn-agent-run-lifecycle/references/providers/dsh.md`
- `cn-agent-tool-protocol/references/providers/dsh.md`
