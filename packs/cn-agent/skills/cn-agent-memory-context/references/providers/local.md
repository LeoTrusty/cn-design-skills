# Local / IDE — memory & context

## Defaults

- Working set = open files, selection, diagnostics, last diffs — pull via tools,
  don't paste whole repos into the prompt.
- Project memory (rules, AGENTS.md, .cursor rules): treat as pinned policy with
  clear ownership; version with the repo.
- Session scratch can live on disk under the workspace; durable "user prefs"
  outside the repo with explicit consent.
- Ignore secrets: `.env`, keychains — never embed in memory stores.
- Compaction: keep file paths + line anchors, not only narrative summary.

## Stress notes

- Huge monorepos → search/retrieve tools beat context stuffing.
- Stale open-file views → re-read before editing.
