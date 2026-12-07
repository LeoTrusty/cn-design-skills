# Runtime surface — deep dive

## Failure → surface

| Failure mode | Prefer |
|--------------|--------|
| Missing files / bad schema | scripts (checker) |
| Model ignores exit code | hooks (Stop/Write) or human |
| Wrong path writes | hooks pre-Write or script path policy |
| Users can’t find stage entry | commands |
| Need setup outside chat | bin/CLI |
| Need isolated persona process | justify agents/ via authority — else second skill pass |

## Agents/ policy (pack default)

Host `agents/` is an **adapter detail**, not an architecture default:

- Verifier independence ≠ must use subagent files.  
- Multi-role pipeline ≠ must ship `.claude/agents`.  
- If host forces agents files for personas, record under host matrix — do not rewrite generic defaults.
