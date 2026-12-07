# Generic (vendor-neutral)

Default when no progressive controller is named.

- Decouple **deploy** (bits in env) from **release** (user exposure).
- Canary minimum: split rule + metrics + **exit criteria** + abort/rollback action.
- Analysis uses SLO-class signals, not vibes; pair with deploy markers.
- Delivery-plane ops kill ≠ in-app product flags — link FE/mobile flag skills for product semantics.
- Controller-specific Analysis templates are mappings only; they do not add new generic options.
