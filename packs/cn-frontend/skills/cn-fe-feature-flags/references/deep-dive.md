# Feature flags — deep dive

## Removal sequence

1. Hold 100% long enough to soak.
2. Delete code branches + obsolete tests; keep retained behavior tests.
3. Deploy.
4. Delete flag definition last (definition-first flips runners to default unexpectedly).

## Classes

| Class | Lifetime | Failure default |
|-------|----------|-----------------|
| Release | days–weeks | prior stable |
| Experiment | one analysis cycle | control |
| Ops | long + review | safe degraded state |
| Entitlement | avoid in flag system | deny via authz |
