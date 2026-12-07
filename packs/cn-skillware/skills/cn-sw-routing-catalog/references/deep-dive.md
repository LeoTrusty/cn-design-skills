# Routing catalog — deep dive

## Description hygiene checklist

- Third person; starts with what the skill **is for**, not "I will…".
- Explicit **Use when** + at least one **do-not-steal** cue vs sibling skills.
- No numbered procedure; no host path dumps; no version trivia.
- After edits: re-run Tier2 near-miss set.

## Catalog field map (vendor-neutral)

| Field | Role |
|-------|------|
| `technical_id` | Stable install / gap-report / eval id |
| display name | Human label only |
| `+triggers` / `-triggers` | Lexical attract / repel |
| `install_groups` | What can be installed together |
| companions | required / recommended / handoff / optional-depth |

## Tier2 contract (what routing owns)

Declare the pairs. Verification owns the harness. Typical cases:

- Pipeline skillware vs toy skill-creator
- Config-overlay vs packaging-release
- This pack vs `cn-agent` / `cn-ai-dev` steal prompts

Failure mode: **description vocabulary**, not "loosen the eval".
