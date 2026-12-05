# Generic — prompt channels

## Defaults

- system/developer = trusted policy; user/tool/retrieve = untrusted data.
- JSON-wrap or structured tool_result for third-party strings.
- Host enforces tool allowlist regardless of what data channels say.
- Escalate: roles → JSON → plan-then-execute → quarantine reader.

## Anti-patterns

- Concatenating docs into the system string.
- "The model was told to ignore injections" as the only control.
