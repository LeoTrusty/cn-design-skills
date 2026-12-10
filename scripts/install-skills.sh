#!/usr/bin/env bash
# Install cn-* skills from packs/ and stewards/ into a host skills directory.
#
# Discovery is dynamic: any directory that owns a SKILL.md under the known
# layouts is a candidate. Counts may change across iterations without updating
# this script.
#
# Hosts (default: cursor):
#   cursor  → ~/.cursor/skills
#   claude  → ~/.claude/skills   (Claude Code)
#   both    → install to cursor then claude
#
# Usage:
#   ./scripts/install-skills.sh
#   ./scripts/install-skills.sh --host claude
#   ./scripts/install-skills.sh --host both --link
#   ./scripts/install-skills.sh --dry-run
#   CURSOR_SKILLS_DIR=/path ./scripts/install-skills.sh
#   CLAUDE_SKILLS_DIR=/path ./scripts/install-skills.sh --host claude
#
# Exit codes:
#   0  all discovered skills installed (or dry-run completed)
#   1  usage / fatal precondition failure
#   2  partial failure (some skills failed; others may have succeeded)

set -u

readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

HOST="cursor" # cursor | claude | both
DEST_OVERRIDE=""
MODE="copy" # copy | link
DRY_RUN=0
VERBOSE=0

ok_count=0
fail_count=0
skip_count=0
replace_count=0

usage() {
  cat <<'EOF'
Usage: install-skills.sh [options]

Install packs/*/skills/*/ and stewards/*/ skills into a host skills directory.

Options:
  --host NAME         Target host: cursor (default), claude, or both
  --link              Symlink skill dirs instead of copying
  --copy              Copy skill dirs (default)
  --dry-run           Print actions only; do not change destination
  --dest DIR          Override destination (single host only; incompatible with --host both)
  -v, --verbose       Print each skill path
  -h, --help          Show this help

Environment:
  CURSOR_SKILLS_DIR   Override cursor skills dir (default: ~/.cursor/skills)
  CLAUDE_SKILLS_DIR   Override claude skills dir (default: ~/.claude/skills)
EOF
}

log()  { printf '%s\n' "$*"; }
warn() { printf 'WARN: %s\n' "$*" >&2; }
err()  { printf 'ERROR: %s\n' "$*" >&2; }

resolve_host_dest() {
  local host="$1"
  case "$host" in
    cursor)
      printf '%s\n' "${CURSOR_SKILLS_DIR:-${HOME}/.cursor/skills}"
      ;;
    claude)
      printf '%s\n' "${CLAUDE_SKILLS_DIR:-${HOME}/.claude/skills}"
      ;;
    *)
      return 1
      ;;
  esac
}

# Safe skill directory name: no path separators / traversal.
is_safe_skill_name() {
  local name="$1"
  [[ -n "$name" ]] || return 1
  [[ "$name" != "." && "$name" != ".." ]] || return 1
  [[ "$name" != */* && "$name" != *\\* ]] || return 1
  return 0
}

# Resolve absolute path; empty on failure.
abs_path() {
  local target="$1"
  if [[ -d "$target" ]]; then
    (cd "$target" && pwd -P) 2>/dev/null || return 1
  elif [[ -e "$target" ]]; then
    local parent base
    parent="$(cd "$(dirname "$target")" && pwd -P)" || return 1
    base="$(basename "$target")"
    printf '%s/%s\n' "$parent" "$base"
  else
    return 1
  fi
}

remove_existing() {
  local dest_path="$1"
  local name="$2"

  if [[ ! -e "$dest_path" && ! -L "$dest_path" ]]; then
    return 0
  fi

  if [[ "$DRY_RUN" -eq 1 ]]; then
    log "  [dry-run] rm -rf ${dest_path}"
    replace_count=$((replace_count + 1))
    return 0
  fi

  if ! rm -rf -- "$dest_path"; then
    err "failed to remove existing skill: ${name} (${dest_path})"
    return 1
  fi
  replace_count=$((replace_count + 1))
  [[ "$VERBOSE" -eq 1 ]] && log "  removed existing: ${dest_path}"
  return 0
}

# Install one skill into DEST (global for current host pass).
install_one() {
  local src="$1"
  local kind="$2" # pack | steward
  local name dest_path src_abs

  name="$(basename "$src")"
  if ! is_safe_skill_name "$name"; then
    warn "skip unsafe skill name from ${src}: '${name}'"
    skip_count=$((skip_count + 1))
    return 0
  fi

  if [[ ! -f "${src}/SKILL.md" ]]; then
    warn "skip ${kind} missing SKILL.md: ${src}"
    skip_count=$((skip_count + 1))
    return 0
  fi

  src_abs="$(abs_path "$src")" || {
    warn "skip unreadable source: ${src}"
    skip_count=$((skip_count + 1))
    return 0
  }

  dest_path="${DEST}/${name}"

  # Refuse to install a skill onto itself (e.g. dest pointing into the repo).
  if [[ "$src_abs" == "$(abs_path "$DEST" 2>/dev/null)/${name}" ]] \
     || [[ "$src_abs" == "$dest_path" ]]; then
    warn "skip self-install: ${name}"
    skip_count=$((skip_count + 1))
    return 0
  fi

  log "→ ${name}  (${kind})"
  [[ "$VERBOSE" -eq 1 ]] && log "  src=${src_abs}"

  if ! remove_existing "$dest_path" "$name"; then
    fail_count=$((fail_count + 1))
    return 0
  fi

  if [[ "$DRY_RUN" -eq 1 ]]; then
    if [[ "$MODE" == "link" ]]; then
      log "  [dry-run] ln -s ${src_abs} ${dest_path}"
    else
      log "  [dry-run] cp -R ${src_abs} ${dest_path}"
    fi
    ok_count=$((ok_count + 1))
    return 0
  fi

  if [[ "$MODE" == "link" ]]; then
    if ! ln -s -- "$src_abs" "$dest_path"; then
      err "symlink failed: ${name}"
      fail_count=$((fail_count + 1))
      return 0
    fi
  else
    # Copy tree; keep permissions; do not follow symlinks inside skill.
    if ! cp -R -P -- "$src_abs" "$dest_path"; then
      err "copy failed: ${name}"
      # Best-effort cleanup of partial copy
      rm -rf -- "$dest_path" 2>/dev/null || true
      fail_count=$((fail_count + 1))
      return 0
    fi
  fi

  if [[ ! -f "${dest_path}/SKILL.md" && ! -L "${dest_path}/SKILL.md" ]]; then
    err "post-install check failed (no SKILL.md): ${name}"
    fail_count=$((fail_count + 1))
    return 0
  fi

  ok_count=$((ok_count + 1))
  return 0
}

# Emit skill directories: kind<TAB>path
# Layouts:
#   packs/<pack>/skills/<skill>/SKILL.md
#   stewards/<skill>/SKILL.md
# Explicitly ignore packs/*/.cursor/skills (local distill tooling copies).
discover_skills() {
  local skill_md dir after_skills rel

  if [[ -d "${REPO_ROOT}/packs" ]]; then
    while IFS= read -r -d '' skill_md; do
      dir="$(dirname "$skill_md")"
      case "$dir" in
        "${REPO_ROOT}/packs/"*/skills/*)
          case "$dir" in
            */.cursor/*|*/.claude/*) continue ;;
          esac
          after_skills="${dir##*/skills/}"
          if [[ "$after_skills" == */* ]]; then
            continue
          fi
          printf 'pack\t%s\n' "$dir"
          ;;
      esac
    done < <(find "${REPO_ROOT}/packs" -type f -name SKILL.md -print0 2>/dev/null)
  else
    warn "packs/ not found under ${REPO_ROOT}"
  fi

  if [[ -d "${REPO_ROOT}/stewards" ]]; then
    while IFS= read -r -d '' skill_md; do
      dir="$(dirname "$skill_md")"
      case "$dir" in
        "${REPO_ROOT}/stewards/"*)
          rel="${dir#"${REPO_ROOT}/stewards/"}"
          if [[ "$rel" == */* || -z "$rel" ]]; then
            continue
          fi
          printf 'steward\t%s\n' "$dir"
          ;;
      esac
    done < <(find "${REPO_ROOT}/stewards" -type f -name SKILL.md -print0 2>/dev/null)
  else
    warn "stewards/ not found under ${REPO_ROOT}"
  fi
}

# Bash 3.2 compatible (macOS /bin/bash): no associative arrays.
name_already_seen() {
  local needle="$1"
  local seen_file="$2"
  local line
  while IFS= read -r line; do
    [[ "$line" == "$needle" ]] && return 0
  done < "$seen_file"
  return 1
}

dedupe_by_name() {
  # stdin: kind\tpath  → stdout same, first wins; warn on duplicate names.
  local kind path name seen_file
  seen_file="$(mktemp "${TMPDIR:-/tmp}/cn-skills-seen.XXXXXX")" || {
    err "cannot create temp file for dedupe"
    return 1
  }

  while IFS=$'\t' read -r kind path; do
    [[ -n "$path" ]] || continue
    name="$(basename "$path")"
    if name_already_seen "$name" "$seen_file"; then
      warn "duplicate skill name '${name}'; keeping first, skip ${path}"
      skip_count=$((skip_count + 1))
      continue
    fi
    printf '%s\n' "$name" >> "$seen_file"
    printf '%s\t%s\n' "$kind" "$path"
  done

  rm -f -- "$seen_file"
}

ensure_dest() {
  local dest="$1"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    return 0
  fi
  if ! mkdir -p -- "$dest"; then
    err "cannot create destination: ${dest}"
    return 1
  fi
  if [[ ! -w "$dest" ]]; then
    err "destination not writable: ${dest}"
    return 1
  fi
  return 0
}

install_to_dest() {
  local host_label="$1"
  local dest="$2"
  local skill_list="$3"
  local kind path

  DEST="${dest/#\~/$HOME}"

  log "----"
  log "host:        ${host_label}"
  log "destination: ${DEST}"
  log "mode:        ${MODE}$([ "$DRY_RUN" -eq 1 ] && printf ' (dry-run)')"
  log ""

  if ! ensure_dest "$DEST"; then
    fail_count=$((fail_count + 1))
    return 1
  fi

  while IFS=$'\t' read -r kind path; do
    [[ -n "$path" ]] || continue
    install_one "$path" "$kind"
  done < "$skill_list"

  return 0
}

parse_args() {
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --host)
        [[ $# -ge 2 ]] || { err "--host requires cursor|claude|both"; exit 1; }
        HOST="$2"
        case "$HOST" in
          cursor|claude|both) ;;
          *)
            err "unknown host: ${HOST} (expected cursor|claude|both)"
            exit 1
            ;;
        esac
        shift 2
        ;;
      --link) MODE="link"; shift ;;
      --copy) MODE="copy"; shift ;;
      --dry-run) DRY_RUN=1; shift ;;
      --dest)
        [[ $# -ge 2 ]] || { err "--dest requires a directory"; exit 1; }
        DEST_OVERRIDE="$2"
        shift 2
        ;;
      -v|--verbose) VERBOSE=1; shift ;;
      -h|--help) usage; exit 0 ;;
      *)
        err "unknown option: $1"
        usage >&2
        exit 1
        ;;
    esac
  done
}

main() {
  parse_args "$@"

  if [[ -n "$DEST_OVERRIDE" && "$HOST" == "both" ]]; then
    err "--dest cannot be combined with --host both (pick one host, or omit --dest)"
    exit 1
  fi

  log "repo:  ${REPO_ROOT}"
  log "hosts: ${HOST}"
  log ""

  local raw_list final_list total
  raw_list="$(mktemp "${TMPDIR:-/tmp}/cn-skills-raw.XXXXXX")" || {
    err "cannot create temp file"
    exit 1
  }
  final_list="$(mktemp "${TMPDIR:-/tmp}/cn-skills-final.XXXXXX")" || {
    rm -f -- "$raw_list"
    err "cannot create temp file"
    exit 1
  }
  # shellcheck disable=SC2064
  trap "rm -f -- '$raw_list' '$final_list'" EXIT

  discover_skills > "$raw_list" || true
  # Run dedupe in-process (no pipe) so skip_count updates stick.
  dedupe_by_name < "$raw_list" > "$final_list" || true

  if [[ ! -s "$final_list" ]]; then
    warn "no skills discovered under packs/ or stewards/"
    exit 1
  fi

  total="$(wc -l < "$final_list" | tr -d ' ')"
  log "discovered ${total} skill(s); installing…"
  log ""

  local dest
  case "$HOST" in
    cursor|claude)
      if [[ -n "$DEST_OVERRIDE" ]]; then
        dest="$DEST_OVERRIDE"
      else
        dest="$(resolve_host_dest "$HOST")" || {
          err "failed to resolve destination for host: ${HOST}"
          exit 1
        }
      fi
      install_to_dest "$HOST" "$dest" "$final_list" || true
      ;;
    both)
      dest="$(resolve_host_dest cursor)" || exit 1
      install_to_dest cursor "$dest" "$final_list" || true
      dest="$(resolve_host_dest claude)" || exit 1
      install_to_dest claude "$dest" "$final_list" || true
      ;;
  esac

  log ""
  log "done: ok=${ok_count}  replaced=${replace_count}  skipped=${skip_count}  failed=${fail_count}"

  if [[ "$fail_count" -gt 0 ]]; then
    exit 2
  fi
  exit 0
}

main "$@"
