# Generic (vendor-neutral)

Default when no deploy platform is named.

- Name the **rollback unit**: artifact digest, config revision, and/or traffic weight.
- List **forward-fix only** changes (destructive migrations) in Clarify.
- Auto-rollback needs threshold **plus hysteresis/confirmation** to avoid flappy CFR.
- Traffic kill without a bit/config action leaves sticky bad state — pair them.
- Keep secret rotation actions detachable from image rollback unless Clarify binds them.
