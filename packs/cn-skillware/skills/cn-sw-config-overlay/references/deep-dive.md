# Config overlay — deep dive

## Compatibility promise

Exposing `release_notes_output_path` means future releases still honor that key.
Prefer fewer keys. Cryptic names (`tmpl_override`) fail conversational customize UX.

## Team vs user files

| File | Scope |
|------|-------|
| `_runtime/custom/<skill>.toml` | Team / repo |
| `_runtime/custom/<skill>.user.toml` | Personal |
| `~/.product/…` | User-global (optional) |

Setup on skill rename must **move** custom files (retired/rename map).

## Core project config vs per-skill customize

- Project-wide output folder → core `config.toml` + `resolve_config`.
- Per-skill template/path → per-skill customize + `resolve_customization`.

## Anti-patterns

1. Skill ships customize keys but hardcodes the same values in prose.  
2. Boolean `enable_foo` instead of the concrete template/path `foo` consumes.  
3. Teaching users to edit install-state scripts by hand every upgrade.  
4. Putting PRD/architecture under `_runtime/` “because it’s config-ish”.  
