# Local / IDE — retrieval

## Defaults

- Prefer workspace search / symbols / ripgrep tools over embedding the whole monorepo.
- Optional local index for docs/; invalidate on file change.
- Do not embed `.env` or secrets paths.
- Cite file path + line range as the receipt.

## Stress notes

- Huge monorepos → scoped retrieval roots; never paste whole trees.
