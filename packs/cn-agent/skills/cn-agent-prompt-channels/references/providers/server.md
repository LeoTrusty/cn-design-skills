# Server / hosted — prompt channels

## Defaults

- Map vendor roles (system / developer / tool / user) explicitly in the adapter.
- Strip or refuse client-supplied "system" overrides from end users.
- After untrusted tool reads, keep consequential tools behind HITL or deny until cleared.
- Log channel provenance on each model call for incident review.

## Stress notes

- Multi-tenant assistants: never share writable instruction memory across users.
