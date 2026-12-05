# Deep dive — typed judgment in harnesses

## Placement map (Jev-shaped jobs → pack)

| Job | Primary owner | Judgment role |
|-----|---------------|---------------|
| Tool risk gate | permissions + typed-judgment | allow/ask/deny grey zone |
| Journey / model route | orchestration / runtime-cost | choice + review band |
| RAG filter / cite verify | retrieval | noul / verify |
| Stop / stuck / completion | orchestration | CONTINUE/HALT |
| Ingress screen | prompt-channels | block/review |
| CI semantic gate | observability-evals | pass/fail signal |

## Contract

```text
state (facts) + questions (typed) → answers + confidence
host: thresholds → action → side effects
```

Abstain / low confidence is a first-class outcome — define the fallback before
calling the judge.
