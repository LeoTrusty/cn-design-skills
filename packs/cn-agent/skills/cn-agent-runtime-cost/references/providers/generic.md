# Generic — runtime & cost

## Defaults

- Hard caps: max tokens in/out, max $, max wall time, max tool calls.
- Measure before optimizing; break down tokens by segment.
- Minify tool JSON schemas; remove unused tools from the turn.
- Truncate tool outputs with explicit markers; fetch more via follow-up tools.
- Route trivial steps to smaller/cheaper models when quality allows.
- Shared retry budget with orchestration.

## Anti-patterns

- Unbounded agent "until done".
- Pasting megabyte logs into the next completion.
- Changing system prompt every turn (kills cache).
