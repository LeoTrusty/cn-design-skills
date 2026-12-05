# Local / IDE — typed judgment

## Defaults

- Hook before shell/network tools; pair with dry-run / snapshot rollback if available.
- User-visible ask band for grey-zone destructive commands.
- Optional MCP judgment tools (`verify` / `gate` / `decide`) as harness plugins —
  still host-enforced.
- Offline/dev: mock judge with fixtures for CI of the gate logic.

## Stress notes

- Malicious README text is input to the gate, not policy — keep channels straight.
