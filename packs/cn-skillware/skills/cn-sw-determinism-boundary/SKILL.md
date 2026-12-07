---
name: cn-sw-determinism-boundary
description: >
  This skill should be used when deciding what skillware must check with scripts
  or hooks versus LLM judgment: fake-complete denial, checker vs verifier split,
  structure ladders (exists/placeholders/sections), exit codes, Output/Stop
  contracts. Use whenever this concern is active, even if they do not name
  `cn-sw-determinism-boundary`.
---

# Determinism boundary

Own the rule: **if a machine can decide it, a script or hook must be able to veto
it.** LLMs judge; they do not certify completion alone. Chat 「done」 is never
an observable.

## When to reach for this

- Building a Determinism table (done claim → observable → veto).
- Splitting **checker** (structure) from **verifier** (judgment).
- Designing per-artifact contract rules (placeholders, section shape, GWT).
- Choosing exit-code / hook policy when agents ignore failures.

## When NOT to

- Pure cognitive knowledge packs with **no** completion claim → catalog + evals may substitute (still not skill-creator).
- Choosing which stages exist → `cn-sw-orchestration`.
- Who may grade quality after checker green → `cn-sw-authority-review` (this block only requires the split).
- Artifact root / DAG topology → `cn-sw-artifact-truth` (checker **consumes** the DAG).

## Clarify first

- **Completion claims?** Which UI/strings mean done / passed / shipped?
- **Observable on disk?** Paths, schemas, placeholders, required headings, scores.
- **Can a regex/parser decide it?** If yes → checker; if needs taste/trace → verifier.
- **Author self-grade risk?** High → independent verifier after checker (`cn-sw-authority-review`).
- **Will the model ignore non-zero exits?** If yes → hooks on Stop/Write (`cn-sw-runtime-surface`).

## The options

| Option | Use when |
|--------|----------|
| **Script checker** | Existence, schema, placeholders, summary-first, GWT/shape, unique verdict line, exit 0/1(/2 usage) |
| **Hook gate** | Must block Write/Stop **even if** the model ignores script exit codes |
| **LLM + Output/Stop contract** | Semantic quality, design fitness — **never alone** for "files exist" |
| **Independent verifier** | Judgment **after** checker green; author ≠ sole grader |
| **Human gate** | Irreversible / prod / legal |

### Checker structure ladder (climb only as needed)

Apply the **next** rung; do not start at “LLM reread the doc”:

1. **Exists + non-empty** — required paths present.
2. **No template leftovers** — `{{…}}`, TBD/待确认 in prose (ignore fenced/code).
3. **Section shape** — e.g. first `##` is Summary/摘要; required Out-of-scope heading.
4. **Typed patterns** — Given-When-Then; single verdict on the verdict line; priority tokens.
5. **Stop** — anything needing “is this testable / does design trace to PRD?” → **verifier**, not more regex.

## Required design output — Determinism table

Every user-visible done claim gets a row:

| Done claim | Observable | Veto | Notes |
|------------|------------|------|-------|
| stage complete | required artifacts + ladder rungs 1–N | script (exit 1) | usage errors → exit 2, not “soft pass” |
| quality OK | rubric / review notes | verifier or human | **only after** checker green |
| continuum continue | checker green + retry under cap | orchestration | |
| shipped | release evidence | human / `cn-delivery-*` | out of deep-write here |

## Behavior under stress

| Stress | Mitigate |
|--------|----------|
| Model announces done with missing files | Checker required before stage advance; hooks deny Stop if red |
| Checker greps inside code fences / examples | Strip fences & inline code before prose tests |
| Verdict line lists both 通过 and 不通过 | Unique-option rule on verdict line |
| Verifier asked to “also check files exist” | Refuse — regresses to self-grade theater |
| Host ignores exit codes | Add Stop/Write hooks **or** document host gap + force verifier+human |
| Prompt-only complete for demos | Label toy; Pivot to checker before any “production” claim |

## How to apply

1. List every done/passed/complete string the product emits.
2. For each: machine-decidable? → checker rung; else verifier/human.
3. Write Determinism table; wire checker CLI into stage gate.
4. Declare exit codes (0 pass / 1 fail / 2 usage).
5. If ignore-exit risk → pair `cn-sw-runtime-surface` hooks.
6. Hand judgment rows to `cn-sw-authority-review`.
7. Decision table + Stress.

## Dos and don'ts

**Do**
- Keep checker boring and deterministic.
- Fail closed on missing required artifacts.
- Run verifier only on checker-green trees.
- Document what the script **cannot** judge.

**Don't**
- Don't let chat transcript certify stage complete.
- Don't put “is the design good?” in the checker.
- Don't treat exit 0 as quality approval.
- Don't weaken gate keys via overlay (`cn-sw-config-overlay` forbidden list).

## Numbers that matter

| Quantity | Why it changes the pick |
|----------|-------------------------|
| % of done-claims with script veto | under 80% → fake-complete likely |
| Checker runtime | Must stay cheap enough for every stage |
| False-positive rate on placeholders | Over-aggressive patterns block real prose |
| Hosts that honor exit codes | Drives hooks vs script-only |

## Choosing a provider

Default `references/providers/generic.md`. Host-specific hook/exit behavior → host provider under `cn-sw-runtime-surface` / this skill’s generic notes.

## Related building blocks

- `cn-sw-artifact-truth` — *supplies* paths/DAG the checker reads
- `cn-sw-authority-review` — *owns* verifier independence
- `cn-sw-runtime-surface` — *adds* hooks when scripts are ignored
- `cn-sw-verification-stack` — *tests* that traps stay red without gates
- `cn-sw-config-overlay` — *forbids* overlay disabling checker policy

## References

- `references/deep-dive.md`
- `references/providers/generic.md`
