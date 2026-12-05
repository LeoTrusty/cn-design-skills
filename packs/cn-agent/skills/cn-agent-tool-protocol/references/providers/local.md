# Local / IDE / desktop agent — tool protocol

## Defaults

- Filesystem and shell tools are high-blast-radius; prefer scoped workspace roots.
- Canonicalize paths; reject `..` escapes outside the workspace.
- Shell: prefer argv arrays over string concatenation; avoid unsanitized
  interpolation from model text.
- Editor/LSP tools: return structured diffs or ranges, not entire buffers when
  possible.
- Browser/automation tools: isolate profiles; clear cookies between untrusted
  sites when policy requires.
- Local MCP: still allowlist which servers start; user install ≠ automatic trust.

## Stress notes

- User pastes secrets into chat → tools that echo env/files must redact.
- Long-running local commands → timeout + cancel tokens; don't block the loop forever.
