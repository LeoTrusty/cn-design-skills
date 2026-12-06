# Observability — deep dive

## Symbolication checklist

1. CI uploads dSYM / R8/ProGuard mapping per build.
2. Maps stay private to the crash backend.
3. Verify symbolicate success rate after each pipeline change.
4. Stamp the same release id on binary, crash SDK, and perf events.
