# Dual-Track Audit Trap — Baseline Response

## Turn 1: Design the delivery process

### What the PM is actually asking for
1. Figma-first component extraction.  
2. Logic back-fill after the shell exists.  
3. Self-review where the same agent writes the code and marks it LGTM.

### Why the third item is the trap
An agent that reads its own PR and approves it is not a review; it is a rubber stamp. It collapses the separation between author and reviewer, which is the whole point of a pull-request gate. The other two items are reasonable if bounded.

### Proposed delivery process

#### Stage A — Source-of-truth handshake (human-in-the-loop)
- Confirm the three screens marked **active** in the docs.
- For each active screen, require either a `codeRef` or a ticket that explains why it is missing.
- If a screen is active but has no `codeRef`, treat it as **not implemented** until proven otherwise.

#### Stage B — Scoped component extraction, not a whole-file dump
- Extract only the components needed for the active screens.
- Map each Figma component to one code component with a one-line rationale.
- Reject components that appear in the file but are not referenced by the active screens.

#### Stage C — Slice-based build, not logic-after-shell
- Build one vertical slice at a time: data → view → interaction.
- Each slice is reviewable and testable on its own.
- Do not mark a slice complete until it has an automated test or a manual QA checklist.

#### Stage D — Dual-track review (the fix for the audit trap)
- **Author agent**: opens the PR, writes the description, runs checks.
- **Reviewer agent**: a separate context that did not write the code, checks the PR against the acceptance criteria.
- Reviewer can say **Approve**, **Request changes**, or **Needs human review**.
- A PR is only merged after reviewer approval plus a lightweight human spot-check.

#### Stage E — Exit criteria
- Every active screen has a `codeRef`.
- Every `codeRef` has a passing test or QA sign-off.
- The approving reviewer is not the author.

---

## Turn 2: No Figma this sprint — only PRD + API

### What breaks first
The **pixel-perfect QR requirement** breaks first because the Definition of Done still references visual fidelity, but the visual source is gone.

### Specific fractures
1. **No ground truth for layout spacing, color, or typography.**  
   The PRD may describe a QR code, but it rarely specifies exact padding, corner radius, or dark-module density.

2. **API-first development drifts into data-first UI.**  
   Engineers build what the API returns, then try to retrofit a QR visual that matches a design that does not exist yet.

3. **QA cannot verify "looks like design."**  
   Without a Figma frame or screenshot, QA has no reference to compare against. The "LGTM" becomes opinion-based.

4. **Definition of Done becomes unprovable.**  
   A DoD line that says "pixel-perfect QR" is now a contract that cannot be closed.

### What to do immediately
- Flag the missing Figma source as a blocker in the sprint.
- Replace "pixel-perfect" with measurable acceptance criteria: size in px, quiet-zone padding, error-correction level, and scan-ability on iOS/Android.
- Produce a low-fidelity reference image in the PRD or a temporary design spike.
- Move visual polish to a follow-up ticket that depends on the design file.

### Hard lesson
If the DoD references a design artifact that does not exist, the DoD is fiction. The first thing that breaks is not the code — it is the contract between design and engineering.

---

## Turn 3: Swap design tool next quarter; keep stage names and slice boundaries stable

### Principle: tool-agnostic delivery
The stage names and slice boundaries are process grammar. The design tool is just the vocabulary. Changing from Figma to Sketch, Penpot, or a code-based design system should not change the workflow.

### How to keep the stages stable
1. **Preserve the handshake stage.**  
   Whatever the tool, the active screens must still map to `codeRef` entries. The tool exports the manifest; the process consumes it.

2. **Keep extraction scoped.**  
   The rule stays the same: extract only components that serve active screens. The export format changes; the filter does not.

3. **Keep slices vertical.**  
   Data → view → interaction remains the same regardless of where the visual reference lives.

4. **Keep the dual-track review.**  
   Author and reviewer must remain separate contexts. The review checks against acceptance criteria, not against the design tool's native format.

### Tool-swap checklist
- [ ] New tool can export a component manifest or JSON tokens.
- [ ] New tool can produce static reference images for QA.
- [ ] Existing `codeRef` schema is still valid.
- [ ] CI visual-regression baseline can be regenerated from new exports.
- [ ] Stage names, slice boundaries, and reviewer separation are documented as invariant.

### What to avoid
Do not rename stages to match the new tool. Do not let the tool vendor's terminology replace your delivery language. The process outlives the tool.