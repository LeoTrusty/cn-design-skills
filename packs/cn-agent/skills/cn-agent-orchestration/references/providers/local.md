# Local / IDE — orchestration

## Defaults

- Interactive loop; user can interrupt / steer between steps.
- Prefer short plans the user can see in the UI.
- Background long commands with cancel; don't freeze the editor.
- Subagents: clear scope (e.g. explore vs edit); return structured summaries.
- Respect user "stop" as abort; leave workspace consistent.

## Stress notes

- Nested subagents exploding token use → depth limit.
- Auto-run vs ask modes map to permission tiers, not separate orchestrators.
