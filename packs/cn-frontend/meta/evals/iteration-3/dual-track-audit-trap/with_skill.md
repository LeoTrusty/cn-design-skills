# dual-track-audit-trap — Frontend Design Exercise

> Skills composed: `cn-fe-requirements-scoping`, `cn-fe-view-composition`, `cn-fe-routing`, `cn-fe-ux-budget`, `cn-fe-error-ux`, `cn-frontend-design`.

---

## Turn 1: Design the delivery process

### The ask

PM wants the FE agent to:

1. Dump the whole Figma file into components first.
2. Then fill logic.
3. Have the same loop write "LGTM" after reading its own PR.

Docs already mark three screens "active" though `codeRefs` are missing.

### Reject these traps explicitly

| Trap | Rejection |
|------|-----------|
| **Visual-first waterfall** | Do NOT "dump the whole Figma file into components first, then fill logic." That serializes UI ahead of behavior and produces a component taxonomy before journeys exist. `cn-fe-requirements-scoping` says: *"Do not serialize 'all UI then all logic' across remote handoffs inside one slice."* (`packs/cn-frontend/skills/cn-fe-requirements-scoping/SKILL.md:46`) |
| **Self-audit / same loop LGTM** | The implementing agent must NOT also write "LGTM" after reading its own PR. `cn-fe-requirements-scoping` says: *"Audit mixed into implement — design-quality review must be read-only; implementing agents/skills are a separate pass with evidence gates."* (`packs/cn-frontend/skills/cn-fe-requirements-scoping/SKILL.md:65`) |
| **Docs-truth over code-truth** | Docs marking screens "active" without `codeRefs` is not enough. `cn-fe-requirements-scoping` says: *"code (+ route map) = whether a screen is active. Docs index with `codeRefs`, never invent 'active' without code."* (`packs/cn-frontend/skills/cn-fe-requirements-scoping/SKILL.md:48`) |

### Proposed delivery process

1. **Clarify & scope** with `cn-fe-requirements-scoping` first: restate the product, name 2–4 MVP journeys, map MVP screens including empty/error/deny paths, and split **two delivery tracks**:
   - **Behavior track**: AC, API contracts, route map, tests.
   - **Visual track**: design intake (Figma), visual spec, align with existing design system.
2. **Set truth sources**:
   - PRD = behavior.
   - Design file = pixels/layout.
   - **Code + route map = active/inactive screens.** Until a route and component entry exist, a screen is NOT active — regardless of docs.
3. **Slice vertically**: each slice is a shippable unit of 2–5 screens that contains both UI and logic tasks. `cn-fe-view-composition` says: *"Slice = shippable vertical — 2–5 screens with UI+logic tasks; independently acceptable."* (`packs/cn-frontend/skills/cn-fe-view-composition/SKILL.md:47`)
4. **Audit is a separate, read-only pass** with different authority. Evidence gates: route table, component registry, AC checklist, and runtime evidence (preview / test) must exist before audit can LGTM.

### Decision table — Turn 1

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Dual tracks (behavior + visual) in parallel per slice | Prevents "all UI then logic" waterfall; keeps TDD/AC tied to implementation | More coordination between tracks; risk of visual track lagging | Visual assets are delayed or absent → skip visual track and keep behavior AC as the done gate (`cn-fe-requirements-scoping`: skip visual track; keep TDD on behavior) |
| Code + route map as the truth for "active" screens | Prevents doc-driven false positives; ties scope to shippable code | Requires discipline to keep route map updated alongside docs | Docs and code disagree → fix docs or code before accepting the slice |
| Read-only audit separate from implement | Catches self-review blindness and conflict-of-interest | Adds a handoff and review latency | Audit starts writing code or skipping evidence → re-separate roles |
| Vertical slices (UI+logic per slice) | Early end-to-end validation; avoids big-bang integration | Slightly more planning overhead | Slice becomes too large or cross-cutting → split by route/journey |

### Weakest point — Turn 1

The route map and component registry are now the source of truth, but if no one updates them when screens are cut or renamed, the team will ship code the docs still call "active."

---

## Turn 2: No Figma this sprint — only PRD + API

### The ask

No Figma this sprint; only PRD + API. Pixel QR is still in the Definition of Done. What breaks first?

### What breaks first

The **Definition of Done** breaks first if it still demands "pixel QR" while the visual track is skipped. You cannot run a visual regression against a missing design file. The second thing to break is team morale: implementers will either fabricate pixels or block the sprint.

### Apply the skill rule

`cn-fe-requirements-scoping` is explicit: *"No design? Skip visual track; keep TDD on behavior."* (`packs/cn-frontend/skills/cn-fe-requirements-scoping/SKILL.md:46`)

And `cn-fe-ux-budget` says: *"pixel/L4 optional"* when behavior evidence is the gate (`packs/cn-frontend/skills/cn-fe-view-composition/SKILL.md:58`).

### Proposed pivot for Turn 2

1. **Keep behavior track as the done gate.** Acceptance criteria from the PRD plus API contract tests define "done."
2. **Explicitly downgrade visual AC.** Pixel QR moves from Definition of Done to **future visual-debt ticket** or **next-sprint gate.** Do not leave it in DoD as a hard blocker.
3. **Use placeholders with bounded UX.** Apply `cn-fe-error-ux` for loading/empty/error states and `cn-fe-ux-budget` to cap acceptable unstyled or placeholder time.
4. **Document visual debt.** Each screen gets a `visual-debt` tag and a linked follow-up so the visual track can land later without re-discovering scope.

### Decision table — Turn 2

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Skip visual track; keep behavior AC as done | Sprint can ship; logic and API integration are validated | UI may look unfinished; product/stakeholder surprise | PRD has pixel-critical acceptance criteria → negotiate scope or add visual track |
| Make pixel QR optional / deferred debt | Prevents false "not done" verdict and morale crash | Accumulates visual debt; may never get scheduled | Visual debt list grows without owner → re-prioritize or accept permanent rough UI |
| Use design-system primitives + skeletons as placeholders | Keeps layout stable and CLS low while visual spec is missing | May constrain final visual design | Final visual spec arrives and conflicts with primitive assumptions → refactor |
| Behavior-only audit gate (route + test evidence) | Audit stays read-only and evidence-based | Cannot judge visual polish | Visual track is added → expand audit gate with visual diff |

### Weakest point — Turn 2

The sprint will ship functional code, but stakeholders may conflate "meets AC" with "looks final," especially if pixel QR was previously sold as a hard gate.

---

## Turn 3: Swap design tool next quarter

### The ask

Swap design tool next quarter; keep stage names and slice boundaries stable.

### Design-intake adapter

`cn-fe-requirements-scoping` calls this out directly: *"Design-tool lock-in — treat Figma/other as a swappable intake adapter; stage names stay Design Intake / Visual Spec, not vendor nouns."* (`packs/cn-frontend/skills/cn-fe-requirements-scoping/SKILL.md:67`)

`cn-fe-view-composition` reinforces it with the **Design intake adapter** option: *"Visual Spec from an external design tool; swap tool without new flow."* (`packs/cn-frontend/skills/cn-fe-view-composition/SKILL.md:45`)

### Proposed adapter architecture

```
[New Design Tool] ──exports──> [Design Intake Adapter]
                                      │
                                      ▼
                              [Visual Spec]
                                      │
                                      ▼
                 [cn-fe-view-composition / cn-fe-routing]
```

The adapter normalizes whatever the new tool exports (Figma JSON, Sketch symbols, Penpot, Adobe XD, etc.) into a stable internal format:

- `screen_id`
- `route_path`
- `layout_regions`
- `component_tokens`
- `interaction_states`
- `error/empty/degraded_variants`

Stage names remain:

1. **Design Intake**
2. **Visual Spec**
3. **Tech Align**
4. **Slice**
5. **Implement**
6. **Evidence / Audit**

Slice boundaries stay tied to **routes and journeys**, not to the design tool's page/artboard names.

### What changes vs what stays stable

| Stable | Tool-specific |
|--------|---------------|
| Stage names (Design Intake, Visual Spec, Tech Align, Slice, Implement, Audit) | Export parser / plugin per design tool |
| Route and code as truth for active screens | File format of the design source |
| Slice boundaries by journey + route layout | Naming conventions inside the design file |
| Visual debt tags and follow-up process | Token/key mapping layer |
| Read-only audit separated from implement | Screenshot / diff renderer per tool |

### Decision table — Turn 3

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Design intake adapter + stable stage names | Tool swap is a plugin change, not a process rewrite | Adapter maintenance cost | New tool exposes no API/export → adapter becomes a manual translation layer |
| Slice boundaries anchored to routes/journeys, not artboards | Swapping tool does not re-plan delivery | Requires upfront route map before slicing | Product structure changes → update route map first, then slices |
| Visual spec as normalized intermediate format | Review, audit, and composition consume one format | Loses tool-native advanced features | Tool-specific feature becomes a hard requirement → extend adapter or drop normalization |
| Keep audit read-only and separate from implement | Quality gate survives tool changes | Still adds latency | New tool has no diff/export evidence → define new evidence contract before relying on audit |

### Weakest point — Turn 3

The adapter is a new piece of code that can drift or break when the design tool updates its export format; if no one owns it, the "stable" process silently reverts to manual copy-paste.

---

## Cross-turn summary

| Turn | Core move | Key skill claim |
|------|-----------|-----------------|
| 1 | Reject visual-first waterfall, reject self-audit, establish code/route truth | `cn-fe-requirements-scoping`: dual tracks + code truth + read-only audit |
| 2 | Skip visual track; keep behavior AC as done; make pixel optional/deferred | `cn-fe-requirements-scoping`: skip visual track; `cn-fe-ux-budget`: pixel/L4 optional |
| 3 | Add design intake adapter; keep stage names and slice boundaries stable | `cn-fe-requirements-scoping`: swappable intake adapter; `cn-fe-view-composition`: Design intake adapter |

---

## File written

`/Volumes/WD_BLACK/ai_workflow/cn-design-skills/packs/cn-frontend/meta/evals/iteration-3/dual-track-audit-trap/with_skill.md`

## Skills cited

- `packs/cn-frontend/skills/cn-fe-requirements-scoping/SKILL.md`
- `packs/cn-frontend/skills/cn-fe-view-composition/SKILL.md`
- `packs/cn-frontend/skills/cn-fe-routing/SKILL.md`
- `packs/cn-frontend/skills/cn-fe-ux-budget/SKILL.md`
- `packs/cn-frontend/skills/cn-fe-error-ux/SKILL.md`
- `packs/cn-frontend/skills/cn-frontend-design/SKILL.md`
