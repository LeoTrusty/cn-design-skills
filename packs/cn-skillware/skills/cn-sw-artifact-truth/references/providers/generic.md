# Artifact truth — generic

- Prefer separate output root from install-state (`_output/` vs `_runtime/`).
- DAG columns: id, path, stage, requires, kind∈{artifact,overlay,checkpoint}.
- Markdown: summary-first when multi-agent skim matters.
- Template priority: project → shipped → fill.
- Update must not delete output root.
- Chat is not a handoff.
