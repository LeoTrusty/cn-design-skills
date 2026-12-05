# Distill round — retrieval / prompt-channels / run-lifecycle

**Inputs:** user scope confirm; LangChain Deep Agents going-to-production;
SSE vs WS / dual-stream notes; prompt-channel / injection patterns; RAG hybrid/citation literature (decision-level only).

## Validate (summary)

| Claim | Decision | Landing |
|-------|----------|---------|
| KB/RAG options ≠ memory tiers | ACCEPT | new `cn-agent-retrieval` |
| Trusted vs untrusted message channels | ACCEPT | new `cn-agent-prompt-channels` |
| thread/run/checkpoint/dual-stream | ACCEPT | new `cn-agent-run-lifecycle` |
| LangSmith/langgraph.json encyclopedia | REJECT | optional one-liner in server provider |
| Multi-agent RAG swarm as default | REJECT | anti-pattern in retrieval |
| Shared memory poisoning | ACCEPT | permissions server + memory/retrieval |

`allow-new-block`: yes (user confirmed).
