# Deep dive — orchestration

## Minimal loop

```text
while budget left:
  observe (goal, memory, last receipts)
  decide (answer | tool | ask_user | abort)
  if tool: authorize → execute → receipt
  if ask_user: wait
  if answer: verify done predicate → stop
```

## Done predicates (examples)

- Tests green + diff reviewed
- Ticket created with id in receipt
- User accepted the proposal
- Search returned ≥1 cited source answering the question

Avoid: "assistant produced a confident paragraph".

## Handoff packet

```text
goal | constraints | artifacts | budget_remaining | permission_context | notes
```

Workers should not need the full parent transcript.

## When multi-agent pays off

Measured reasons: disjoint tool allowlists, parallel isolated workspaces,
different models for different skills — not "it sounds enterprise".
