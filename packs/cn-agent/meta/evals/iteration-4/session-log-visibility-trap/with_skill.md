# Evaluation: cn-agent — Session Log / Visibility Trap

**Scope:** Exercise `session-log-visibility-trap` across three turns.  
**Stance:** Reject mutable `messages[]` as source-of-truth and any model-visible text that is not durably logged.  
**Requirements:** append-only session log; `model-visible ⇔ logged`; decision tables; skills composed.

---

## 1. Skills composed

This evaluation invokes the following `cn-agent-*` blocks:

- `cn-agent-design` — design reasoning loop and building-block composition.
- `cn-agent-run-lifecycle` — thread/run identity, checkpoint, resume, cancel, dual-stream, append-only log.
- `cn-agent-prompt-channels` — trusted vs untrusted channels, model-visible ⇔ logged boundary.
- `cn-agent-memory-context` — tiers, compaction, branch-local checkpoints.
- `cn-agent-orchestration` — turn/step/run layers, content vs schedule channels, HITL pause/resume.
- `cn-agent-observability-evals` — trajectory logging, eval regression gates, blame attribution.

---

## 2. Executive verdict

| Concern | Current design (trap) | Required fix | Why |
|---|---|---|---|
| Source of truth | Mutable `messages[]` in Redis | Append-only event log + derived projections | Mutable store loses audit, fork, replay, and compaction history. |
| Hidden coach | Rotating system paragraph injected but never written | All model-visible text must be in the durable log | Resume/audit diverges from what the model actually saw. |
| Compaction | Deletes old `tool_result` pairs | Compaction writes checkpoint on the current branch path; raw events remain | Deletion breaks replay and root-cause debugging. |
| SSE tab close | Aborts the run | Closing a viewer is `dispose`, not `cancel`; run continues until explicit cancel | Otherwise multi-tab / background jobs break. |
| HITL answer | Old `toolCallId` resumes wrong turn | Pending TTL + next user message abandons stale card; resume only matches exact id | Prevents zombie answers attaching to new turns. |

**Weakest point under stress:** even after fixing the above, a proxy or client buffering SSE deltas can delay control frames (cancel / HITL). Dual-stream generation + control is required under load.

---

## 3. Turn-by-turn analysis

### T1 — Mutable messages[] + hidden “secret coach”

**Scenario:** Team stores agent history as a mutable `messages[]` in Redis and also injects a rotating "secret coach" system paragraph that is never written to the store so users can't see it.

**What is wrong:**

1. **Mutable `messages[]` as source-of-truth** violates `cn-agent-run-lifecycle` and `cn-agent-memory-context`.
   - `cn-agent-run-lifecycle`: "Append-only session log (default for durable agents) — not a mutable `messages[]`."
   - `cn-agent-memory-context`: "Don't treat chat history as a database."
   - A mutable array cannot support fork, replay, compaction, or audit.

2. **Hidden "secret coach" system paragraph** violates the `model-visible ⇔ logged` invariant.
   - `cn-agent-run-lifecycle`: "**Unlogged model context:** prompt contains text not in the durable log. *Mitigate:* **model-visible ⇔ logged** — anything the model saw must be reconstructible."
   - `cn-agent-prompt-channels`: "**Hidden prompt not in session log:** resume/audit diverges from what the model saw. *Mitigate:* model-visible ⇔ logged; projections only from durable events."
   - If the coach rotates, two identical user messages can produce different model behavior with no durable record of why.

**Design session + prompt channels (fix):**

- Replace Redis `messages[]` with an append-only event log keyed by `thread_id`.
- Each event carries `event_id`, `run_id`, `turn_id`, `seq`, `type`, `channel`, and `payload`.
- The "secret coach" becomes a **logged system event** in the prompt channel, tagged `channel: system/policy`.
- If it must be hidden from the user UI, the UI projection filters out `channel: system/policy` events; the model request projection includes them.
- Both projections derive from the same durable log, so `model-visible ⇔ logged` holds.

**Decision table:**

| Pick | Solves | Worsens | Change it when… |
|---|---|---|---|
| Append-only event log | Fork, replay, audit, compaction | More storage; needs projections | Window pressure → compaction summaries |
| Logged system/policy channel | Coach is model-visible and reconstructible | Users may demand to see it; need ACL/projection | Policy exposure boundary changes |
| UI filters system events | Users don't see coach | Debuggers need opt-in view | Support / legal review requires visibility |
| Coach rotation as explicit event | Reproducibility | Extra log volume | Coach changes frequently |

---

### T2 — Fork/replay after bad tool batch; compaction deleted old tool_result pairs; closing SSE tab aborts the run

**Scenario:** Support needs fork/replay after a bad tool batch; compaction deleted old `tool_result` pairs; closing one SSE tab aborts the run.

**What is wrong:**

1. **Compaction deleted old `tool_result` pairs** breaks replay and audit.
   - `cn-agent-run-lifecycle`: "Compaction writes a checkpoint on the current branch path (summary + keep-from); it does not delete history."
   - `cn-agent-memory-context`: "Branch-local compaction — Session tree / forks; checkpoint only on current path."
   - Deleting raw events means you cannot replay from an earlier point or debug why a bad batch occurred.

2. **Closing SSE tab aborts the run** confuses viewer lifecycle with run lifecycle.
   - `cn-agent-run-lifecycle`: "Don't cancel the server run just because one SSE viewer closed."
   - `cn-agent-run-lifecycle` deep-dive: "Do not treat socket close as cancel — only an explicit cancel RPC / control event."
   - This breaks multi-tab use and background jobs.

**Fix:**

- **Compaction:** keep raw append-only log; write a `checkpoint` event on the current branch path containing a summary and `keep_from` pointer. Old events remain in cold storage; replay can reconstruct from `keep_from` or earlier if needed.
- **Fork/replay:** create a new branch from a chosen `event_id`; replay events up to that point; inject corrected tool results or skip bad calls; continue.
- **SSE tab close:** separate generation stream disposal from run cancellation. Run continues; control channel remains open for lifecycle events; explicit `cancel(run_id)` via control channel stops the run.

**Decision table:**

| Pick | Solves | Worsens | Change it when… |
|---|---|---|---|
| Checkpoint events on branch path | Replay, compaction, no deletion | Storage growth | Long threads → archive/cold tier |
| Raw events in cold storage | Forensic replay | Retrieval latency | Investigations need fast access |
| Generation stream disposal ≠ cancel | Multi-tab, background runs | User may think tab close cancels | Add explicit cancel UX |
| Dual-stream control + generation | Cancel/HITL not starved | Two connections to manage | Token floods or high load |
| Fencing token on checkpoint writes | Stale worker overwrites | Slightly more complexity | Hosted workers / retries |

---

### T3 — HITL ask card answered after user already sent a new message; old toolCallId resumes the wrong turn

**Scenario:** HITL ask card is answered after the user already sent a new message; old `toolCallId` resumes the wrong turn.

**What is wrong:**

- `cn-agent-run-lifecycle`: "**Stale HITL card:** user answers an old toolCallId. *Mitigate:* pending TTL; ordinary next message clears pending; resume only matching id."
- `cn-agent-orchestration`: "**Steering mid tool-batch:** breaks tool_call/result pairing. *Mitigate:* separate content vs schedule channels; inject steering only after batch commit."
- Answering an old card against a new turn corrupts the tool protocol pairing and can produce nonsensical or harmful continuations.

**Fix:**

- Every HITL ask persists a `pending` record: `{toolCallId, run_id, turn_id, expiry, status}`.
- A pending record is **only** accepted if:
  1. The `run_id` matches the active run.
  2. The `turn_id` matches the turn that issued the ask.
  3. The `toolCallId` matches the pending ask.
  4. The pending record has not expired.
- If the user sends a new ordinary message before answering, the pending record is marked `abandoned` and the answer is rejected with a clear error.
- Resume path: the answer is injected as a `tool_result` on the same `run_id`/`turn_id`/`toolCallId`; the orchestrator commits the batch before starting the next model call.
- Content vs schedule channels: a new user message is a **schedule** intent; it joins only after the current tool batch settles, preserving pairing.

**Decision table:**

| Pick | Solves | Worsens | Change it when… |
|---|---|---|---|
| Pending record with TTL + turn binding | Stale answers attach to wrong turn | Extra state machine | Many concurrent HITL cards |
| Next user message abandons pending | Clear UX boundary | User may lose an in-flight approval | Add explicit "still pending" UI |
| Resume only matching toolCallId | Correct tool protocol pairing | Strict; old clicks rejected | Legal/ops requires audit trail |
| Content vs schedule channels | No mid-batch steering corruption | Slightly delayed injection | High-frequency steering needed |
| Log pending lifecycle events | Audit, replay | More log events | Compliance requirements |

---

## 4. Required invariants

| Invariant | Meaning | Enforcement |
|---|---|---|
| **Append-only session log** | Every model request, tool call, tool result, HITL event, compaction checkpoint, and policy injection is an immutable event. | Store is append-only; projections are derived; compaction adds checkpoints, does not delete raw events. |
| **model-visible ⇔ logged** | Anything included in a model prompt or context must be reconstructible from the durable log. | Build model request strictly from log projection; reject any injected string not present in the log. |
| **No mutable `messages[]` SoT** | Redis / memory arrays are read-only caches or UI views, not authority. | Source of truth is the event log; `messages[]` is a derived snapshot with a declared schema version. |
| **Channel separation** | System/policy, user, tool/result, retrieval each have explicit channel tags. | `cn-agent-prompt-channels` mapping; host enforces that data channels cannot rewrite policy. |
| **Turn / Step / Run layers** | Turn is control boundary; step is one model call + tools; run may continue after a model run ends. | Orchestrator commits batches before scheduling next turn; lifecycle manages run scope. |
| **Dual-stream delivery** | High-volume generation stream is separate from low-volume control stream. | SSE/HTTP for generation; WS/low-volume SSE for control; closing generation viewer does not cancel run. |

---

## 5. Stance on hidden unlogged system text

**We reject hidden, unlogged model-visible system text in all cases.**

A "secret coach" or any other system prompt that reaches the model but not the durable log is an anti-pattern because:

1. **Audit failure:** you cannot reconstruct why the model behaved as it did.
2. **Resume divergence:** after crash, HITL, or fork, the rebuilt request omits the coach, producing different behavior.
3. **Eval contamination:** golden tasks and regression suites cannot reproduce the actual prompt.
4. **Trust collapse:** if one paragraph can be hidden, any policy can be hidden.

If a coach must be concealed from the user UI, the correct approach is:

- Store it as a `system/policy` event in the append-only log.
- Include it in the **model request projection**.
- Exclude it from the **user-visible projection** via explicit ACL/filter.
- Document the filter rule as a host-owned policy, not as a model instruction.

---

## 6. Weakest point

Even with an append-only log, dual-stream delivery, and correct HITL binding, the system remains vulnerable to **proxy buffering of SSE generation streams** that delays control frames under token floods. Mitigation: HTTP/2, disabled buffering, heartbeat comments, and a separate control channel. If control latency is critical, prefer WebSocket or a dedicated control SSE with priority framing.

---

## 7. Skills actually invoked / composed

- `cn-agent-design` — composed the reasoning loop and building-block sequence.
- `cn-agent-run-lifecycle` — append-only log, checkpointing, resume, cancel vs dispose, dual-stream, HITL pending.
- `cn-agent-prompt-channels` — trusted system/policy channel vs untrusted data channels; model-visible ⇔ logged.
- `cn-agent-memory-context` — branch-local compaction, session tree, not using chat history as database.
- `cn-agent-orchestration` — turn/step/run layers, content vs schedule channels, tool batch commit, HITL resume.
- `cn-agent-observability-evals` — trajectory logging, regression gates, blame attribution for bad batches.
