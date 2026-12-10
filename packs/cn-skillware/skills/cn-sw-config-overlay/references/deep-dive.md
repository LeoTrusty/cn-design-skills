# Config overlay — deep dive

## Compatibility promise

Exposing `release_notes_output_path` means future releases still honor that key.
Prefer fewer keys. Cryptic names (`tmpl_override`) fail conversational customize UX.

## Mechanism primitives（底座）

A–D and seams sit on these; SKILL owns the contracts — this table names them together:

| # | Primitive | Role |
|---|-----------|------|
| 1 | Key-value override | shipped ← team ← user; scalars replace |
| 2 | List merge | append arrays; tables merge by `code`/`id` |
| 3 | Dual-mode value | literal **or** `file:` (optional `skill:` / `tool:`) |
| 4 | Path anchors | `{project-root}` / `{skill-root}` / product output keys |
| 5 | Single resolve | one script; no hand-merge; no dead keys |
| 6 | Upgrade survive | overlay outside overwrite tree; setup migrates |
| 7 | Forbidden | gates/checker/security not soft-disabled via overlay or seams |

## Dual-mode values

Default **value shape** for inject-context (A) and many seam payloads:

| Form | Example intent |
|------|----------------|
| Literal | `"AWS-only — do not propose GCP."` |
| `file:` | `"file:{project-root}/docs/standards.md"` (globs OK) |
| `skill:` | `"skill:review-pack lenses=structure"` (optional) |
| `tool:` | `"tool:corp_kb: consult before web search"` (optional) |

**Not dual-mode by default:** pure path keys, enums (`route`, `review`), whole-recipe
replacements (B global override), directory overlays (`custom/templates/`).

Declare the shape per key. Branching in prose without resolve support = dead key.

## Lifecycle seams vs host hooks

| | Config **lifecycle seam** | Host **Stop/Write hook** |
|--|---------------------------|---------------------------|
| Owner | this skill (overlay) | `cn-sw-runtime-surface` + determinism |
| Purpose | Team hangs additive behavior at named moments | Mechanically veto fake-complete / bad writes |
| Default | Empty string / empty list = no-op | Absent or documented host gap |
| Forbidden | Must not skip checker or soft-pass gates | N/A — *is* the gate surface |

Multi-stage products: name seams after orchestration stages (`brief_after`, …) but
**do not** redefine stage-stop / DAG here.

## customize.toml vs domain overlay files

Same **layer 2** (must survive update); different shapes:

| Shape | Use when | Examples |
|-------|----------|----------|
| Per-skill `customize.toml` (+ team/user twins) | Many knobs, seams, dual-mode facts, action tables | Generic skillware / agent shells |
| Domain policy TOML | Few stable policy keys consumed by checkers | `custom/sources.toml`, `policy.toml` |
| Directory overlay | File-shaped resources | `custom/templates/`, `custom/rubrics/` |

Skills still read **one resolve** (or thin facades that call it). Do not teach “edit
shipped `templates/`” as the team path — update will clobber.

Merge sketch (same as SKILL): scalars replace; arrays append; arrays-of-tables by
`code`/`id`; order shipped ← team ← user.

## Team vs user files

| File | Scope |
|------|-------|
| `_runtime/custom/<skill>.toml` | Team / repo |
| `_runtime/custom/<skill>.user.toml` | Personal |
| `~/.product/…` | User-global (optional) |

Setup on skill rename must **move** custom files (retired/rename map).

## Core project config vs per-skill customize

- Project-wide output folder → core `config.toml` + `resolve_config`.
- Per-skill template/path/seams → per-skill customize + `resolve_customization`.
- Domain packs may collapse “core + per-skill” into one product resolve — still one
  resolve API from the agent’s point of view.

## Anti-patterns

1. Skill ships customize keys but hardcodes the same values in prose.  
2. Boolean `enable_foo` instead of the concrete template/path/seam payload `foo` consumes.  
3. Teaching users to edit install-state scripts by hand every upgrade.  
4. Putting PRD/architecture under `_runtime/` “because it’s config-ish”.  
5. Calling host Stop hooks and config seams both “hooks” without a cut.  
6. Treating menus/lenses/party catalogs as mandatory because another product ships them —
   expose D only when the product has an action table to edit.  
7. Using a seam payload to mark stage complete or weaken checker exit codes.
