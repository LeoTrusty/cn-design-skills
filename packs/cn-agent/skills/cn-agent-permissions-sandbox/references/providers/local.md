# Local / IDE / desktop — permissions & sandbox

## Defaults

- Workspace-scoped FS; explicit grants to leave the workspace.
- Shell: confirm first use; optional command allow/deny patterns.
- Separate browser profile for agent automation when possible.
- OS permissions (Full Disk Access, Accessibility) are user-level — document
  what the agent will request and why.
- Network: warn on unexpected hosts; optional local proxy allowlist.
- Don't elevate to admin for routine edits.

## Stress notes

- Malicious repo instructions ("run this curl | bash") → still need host policy.
- Shared machine: per-user profiles; no world-writable agent state dirs.
