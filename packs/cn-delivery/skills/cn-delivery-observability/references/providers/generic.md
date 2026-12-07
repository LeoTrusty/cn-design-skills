# Generic (vendor-neutral)

Default when no observability vendor is named.

- Every promote/cut emits a **deploy marker**: version/digest, time, actor, env, analysis result.
- Progressive analysis uses objective signals (errors, latency, success) annotated by markers.
- Do not duplicate app RUM or service SLO deep-write — link FE/mobile/backend observability.
- Missing marker ⇒ progressive advance is incomplete.
