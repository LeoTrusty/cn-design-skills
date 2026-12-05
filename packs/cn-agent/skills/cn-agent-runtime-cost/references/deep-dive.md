# Deep dive — runtime & cost

## Token sinks (typical agent)

1. Tool schemas (every turn)
2. Tool results / retrieved chunks
3. Conversation history
4. System / policy
5. Model completion

Attack (1)(2)(3) before blaming the model price tier alone.

## Budget composition

```text
run_budget_$ ≥ Σ (model_calls + embeddings + tool_infra) + reserve
run_budget_steps ≥ planner + tools + verifier
```

Enforce in host; surface remaining budget to orchestration.

## Caching practical rules

- Stable prefix: policy, tool defs, static few-shots
- Volatile suffix: user, retrieved, fresh receipts
- Avoid random tool order / JSON key churn in schemas

## Routing sketch

| Step type | Model bias |
|-----------|------------|
| Route / classify | Small |
| Tool arg fill for simple CRUD | Mid |
| Hard reasoning / final synthesis | Large |
| Judge / eval | Separate pinned mid/large |
