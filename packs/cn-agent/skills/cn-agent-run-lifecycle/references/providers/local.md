# Local / IDE — run lifecycle

## Defaults

- Interactive loop; user Stop = cancel in-flight tools.
- Stream tokens into the editor UI; no need for dual-stream until background agents.
- Background agents: explicit run id, cancel token, progress events.
- Persist session scratch on disk optionally; don't pretend crash-proof without a store.

## Stress notes

- Nested subagents: depth/budget tied to parent run id.
