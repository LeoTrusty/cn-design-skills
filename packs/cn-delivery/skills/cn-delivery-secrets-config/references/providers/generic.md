# Generic (vendor-neutral)

Default when no secret manager is named.

- Separate **secret** vs **config**; never commit plaintext secrets or bake into images.
- Prefer a **central secret store + inject / short lease / rotation**; cluster Secret objects are projections, not the org vault.
- Default: secret rotate/rollback is **independent** of image digest rollback.
- Break-glass copy-paste ⇒ audit + rotate + follow-up.
